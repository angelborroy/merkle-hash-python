"""Small binary-string demo for the educational Merkle hash function."""

from merkle_hash import MerkleHash, diffusion_stats


BLOCK_LENGTH = 2
DIGEST_LENGTH = 1
ROUNDS = 3
FIXED_IV = b"\x5a"



def print_diffusion(title: str, a: bytes, b: bytes) -> None:
    total_bits, different_bits, percentage, binary_a, binary_b, markers = diffusion_stats(a, b)
    print(title)
    print(f"Total bits compared: {total_bits}")
    print(f"Different bits: {different_bits}")
    print(f"Diffusion percentage: {percentage:.2f}%")
    print("Bit differences (^ marks different bits):")
    print(f"1: {binary_a}")
    print(f"2: {binary_b}")
    print(f"   {markers}")
    print()



def main() -> None:
    hash_function = MerkleHash(
        digest_length=DIGEST_LENGTH,
        block_length=BLOCK_LENGTH,
        rounds=ROUNDS,
        iv=FIXED_IV,
    )

    binary_message_1 = "01111010011111110100101111111011"
    binary_message_2 = "11111010011111110100101111111011"

    message_1_bytes = bytes.fromhex("7a7f4bfb")
    message_2_bytes = bytes.fromhex("fa7f4bfb")

    digest_1 = hash_function.hash_binary_string(binary_message_1)
    digest_2 = hash_function.hash_binary_string(binary_message_2)

    print(f"IV: {hash_function.initial_iv.hex()} ({hash_function.initial_iv[0]:08b})")
    print(f"Message1: {binary_message_1}")
    print(f"Digest1: {digest_1.hex()} ({digest_1[0]:08b})")
    print(f"Message2: {binary_message_2}")
    print(f"Digest2: {digest_2.hex()} ({digest_2[0]:08b})")
    print()

    print_diffusion("Comparing input messages:", message_1_bytes, message_2_bytes)
    print_diffusion("Comparing output digests:", digest_1, digest_2)


if __name__ == "__main__":
    main()
