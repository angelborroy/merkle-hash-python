"""
Educational Merkle-Damgård style hash function for students learning Python.

This module intentionally keeps the design simple:
- iterative compression over message blocks
- configurable block size and digest size
- random IV by default, or fixed IV for reproducible demos
- rotate-right + XOR + addition compression
- helper utilities for diffusion analysis

Educational use only.
Do not use in production.
"""

from __future__ import annotations

import secrets
from pathlib import Path



def rotate_right(value: int, positions: int) -> int:
    """Rotate an 8-bit integer to the right."""
    positions %= 8
    return ((value >> positions) | ((value << (8 - positions)) & 0xFF)) & 0xFF



def bytes_to_binary_string(data: bytes) -> str:
    """Convert bytes to one binary string."""
    return "".join(f"{byte:08b}" for byte in data)



def binary_string_to_bytes(binary_string: str) -> bytes:
    """Convert a string of 0s and 1s to bytes, padding with zeros if needed."""
    padded = binary_string
    while len(padded) % 8 != 0:
        padded += "0"

    output = bytearray()
    for index in range(0, len(padded), 8):
        output.append(int(padded[index:index + 8], 2))
    return bytes(output)



def diffusion_stats(a: bytes, b: bytes) -> tuple[int, int, float, str, str, str]:
    """Return total bits, different bits, percentage, both binaries, and visual markers."""
    binary_a = bytes_to_binary_string(a)
    binary_b = bytes_to_binary_string(b)

    max_length = max(len(binary_a), len(binary_b))
    binary_a = binary_a.ljust(max_length, "0")
    binary_b = binary_b.ljust(max_length, "0")

    different_bits = sum(1 for x, y in zip(binary_a, binary_b) if x != y)
    percentage = (different_bits / max_length * 100.0) if max_length else 0.0
    markers = "".join("^" if x != y else " " for x, y in zip(binary_a, binary_b))

    return max_length, different_bits, percentage, binary_a, binary_b, markers


class MerkleHash:
    """
    Educational Merkle-Damgård style hash.

    This is intentionally simple and not secure enough for real-world use.
    It exists to help students understand:
    - state / digest evolution
    - block processing
    - padding and message length encoding
    - diffusion
    """

    def __init__(
        self,
        digest_length: int,
        block_length: int,
        rounds: int = 3,
        iv: bytes | None = None,
    ) -> None:
        if digest_length <= 0:
            raise ValueError("digest_length must be greater than 0")
        if block_length <= 0:
            raise ValueError("block_length must be greater than 0")
        if rounds <= 0:
            raise ValueError("rounds must be greater than 0")

        self.digest_length = digest_length
        self.block_length = block_length
        self.rounds = rounds
        self.initial_iv = iv if iv is not None else secrets.token_bytes(digest_length)

        if len(self.initial_iv) != self.digest_length:
            raise ValueError("iv length must match digest_length")

    def _compression_function(self, block: bytes, digest: bytes) -> bytes:
        """Mix one message block into the current digest."""
        result = bytearray(digest)

        for index, block_byte in enumerate(block):
            position = index % len(digest)
            rotated = rotate_right(result[position], 3)
            xored = rotated ^ block_byte
            result[position] = (xored + digest[position]) & 0xFF

        return bytes(result)

    def _message_blocks_with_length(self, message: bytes) -> list[bytes]:
        """Split a message into blocks and encode the total message length."""
        if not message:
            block = bytearray(self.block_length)
            block[0] = 0
            return [bytes(block)]

        blocks = [
            message[index:index + self.block_length]
            for index in range(0, len(message), self.block_length)
        ]

        last_block = blocks[-1]
        length_byte = len(message) & 0xFF

        if len(last_block) == self.block_length:
            length_block = bytearray(self.block_length)
            length_block[0] = length_byte
            blocks.append(bytes(length_block))
        else:
            padded_last_block = bytearray(self.block_length)
            padded_last_block[:len(last_block)] = last_block
            padded_last_block[len(last_block)] = length_byte
            blocks[-1] = bytes(padded_last_block)

        return blocks

    def hash_bytes(self, message: bytes) -> bytes:
        """Hash a byte sequence."""
        digest = self.initial_iv

        for block in self._message_blocks_with_length(message):
            for _ in range(self.rounds):
                digest = self._compression_function(block, digest)

        return digest

    def hash_binary_string(self, binary_string: str) -> bytes:
        """Hash a binary string such as '01010101'."""
        return self.hash_bytes(binary_string_to_bytes(binary_string))

    def hash_file(self, file_path: str | Path) -> bytes:
        """Hash a file using fixed-size blocks and a final block with file length."""
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(path)

        digest = self.initial_iv

        with path.open("rb") as handle:
            while True:
                block = handle.read(self.block_length)
                if not block:
                    break

                if len(block) < self.block_length:
                    padded = bytearray(self.block_length)
                    padded[:len(block)] = block
                    block = bytes(padded)

                for _ in range(self.rounds):
                    digest = self._compression_function(block, digest)

        final_block = bytearray(self.block_length)
        encoded_length = path.stat().st_size.to_bytes(min(8, self.block_length), "big")
        final_block[:len(encoded_length)] = encoded_length

        for _ in range(self.rounds):
            digest = self._compression_function(bytes(final_block), digest)

        return digest

    @staticmethod
    def to_hex(data: bytes) -> str:
        """Convert bytes to hexadecimal."""
        return data.hex()
