"""File hashing demo for the educational Merkle hash function."""

from pathlib import Path

from merkle_hash import MerkleHash, diffusion_stats


DIGEST_LENGTH = 20
BLOCK_LENGTH = 20
ROUNDS = 3
FIXED_IV = bytes.fromhex("00112233445566778899aabbccddeeff00112233")
SAMPLE_FILE = Path("sample.bin")



def print_diffusion(title: str, a: bytes, b: bytes) -> None:
    total_bits, different_bits, percentage, _, _, _ = diffusion_stats(a, b)
    print(title)
    print(f"Total bits compared: {total_bits}")
    print(f"Different bits: {different_bits}")
    print(f"Diffusion percentage: {percentage:.2f}%")
    print()



def compression_once(block: bytes, digest: bytes, rounds: int) -> bytes:
    """Reuse the same compression idea to illustrate one final perturbation."""
    current = digest
    for _ in range(rounds):
        result = bytearray(current)
        for index, block_byte in enumerate(block):
            position = index % len(current)
            rotated = ((result[position] >> 3) | ((result[position] << 5) & 0xFF)) & 0xFF
            xored = rotated ^ block_byte
            result[position] = (xored + current[position]) & 0xFF
        current = bytes(result)
    return current



def main() -> None:
    if not SAMPLE_FILE.exists():
        SAMPLE_FILE.write_bytes(b"Cryptography with Python\nMerkle-Damgard demo\n")

    hash_function = MerkleHash(
        digest_length=DIGEST_LENGTH,
        block_length=BLOCK_LENGTH,
        rounds=ROUNDS,
        iv=FIXED_IV,
    )

    digest = hash_function.hash_file(SAMPLE_FILE)

    print(f"Input file: {SAMPLE_FILE}")
    print(f"Initialization Vector: {hash_function.to_hex(hash_function.initial_iv)}")
    print(f"Digest: {hash_function.to_hex(digest)}")

    file_length = SAMPLE_FILE.stat().st_size
    modified_final_block = bytearray(BLOCK_LENGTH)
    modified_length = (file_length + 1).to_bytes(min(8, BLOCK_LENGTH), "big")
    modified_final_block[:len(modified_length)] = modified_length

    modified_digest = compression_once(bytes(modified_final_block), digest, ROUNDS)
    print(f"Modified Digest: {hash_function.to_hex(modified_digest)}")
    print()

    print_diffusion(
        "Diffusion Analysis (changing only file length by 1 byte):",
        digest,
        modified_digest,
    )


if __name__ == "__main__":
    main()
