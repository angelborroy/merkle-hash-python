# merkle-hash-python

Python version of [`merkle-hash-function`](https://github.com/angelborroy/merkle-hash-function), designed for students learning Python and Cryptography.

This repository follows the same teaching style as [`feistel-cipher-python`](https://github.com/angelborroy/feistel-cipher-python):

- small and readable code
- zero external dependencies
- explicit demos
- easy experiments for students

> Educational use only. This is **not** a secure hash function for production.

## What this project teaches

This project helps students understand:

- iterative hash construction
- compression functions
- initialization vectors (IV)
- message splitting into blocks
- padding and message length encoding
- diffusion analysis
- file hashing with a larger internal state

## Project structure

```text
merkle-hash-python/
├── merkle_hash.py
├── merkle_hash_app.py
├── merkle_hash_file_app.py
└── README.md
```

## Requirements

- Python 3.10 or higher
- No external libraries

## Run the demos

### 1. Binary string demo

```bash
python merkle_hash_app.py
```

This example uses:

- 2-byte blocks
- 1-byte digest
- 3 rounds

It hashes two very similar binary messages and compares:

- input bit differences
- output digest bit differences

This lets students observe diffusion.

### 2. File hashing demo

```bash
python merkle_hash_file_app.py
```

This example uses:

- 20-byte blocks
- 20-byte digest (160 bits)
- 3 rounds

If `sample.bin` does not exist, the script creates it automatically.

## Main module

`merkle_hash.py` contains:

- `MerkleHash`: reusable educational hash class
- `rotate_right()`: helper for 8-bit rotation
- `binary_string_to_bytes()`: helper for binary-string experiments
- `bytes_to_binary_string()`: helper for visualization
- `diffusion_stats()`: helper for diffusion analysis

## Design choices

This Python version mirrors the original Java repository:

- a small demo for binary-string messages
- a file-based demo with 160-bit state
- a compression function based on rotation, XOR, and addition

One change was made on purpose for teaching: the demo apps use **fixed IVs** instead of random IVs. That makes classroom results reproducible, which is usually better when students compare outputs step by step.

The core class still supports random IV generation when no IV is provided.

## Example usage

```python
from merkle_hash import MerkleHash

hash_function = MerkleHash(digest_length=1, block_length=2, rounds=3, iv=b"\x5a")
digest = hash_function.hash_binary_string("01111010011111110100101111111011")
print(digest.hex())
```

## Suggested student exercises

### Exercise 1: change the number of rounds

Try:

```python
ROUNDS = 1
ROUNDS = 5
ROUNDS = 10
```

Check how the digest changes.

### Exercise 2: change the IV

Use a different fixed IV and compare the output.

### Exercise 3: modify the compression function

In `merkle_hash.py`, replace:

```python
result[position] = (xored + digest[position]) & 0xFF
```

with a simpler or different operation and compare the diffusion.

### Exercise 4: flip one input bit

Change just one bit in the binary message and measure how many digest bits change.

### Exercise 5: hash a different file

Replace the sample file content and compare the new digest.

## Why this is not secure

This implementation is intentionally simple for educational purposes.

Real cryptographic hash functions require much stronger design, analysis, and attack resistance. This project is only meant to help students understand the main ideas behind iterative hash construction.

## License

GPL-3.0, same as the original repository.
