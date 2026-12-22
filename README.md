# AsymCrypt - RSA and Elliptic-Curve Cryptography Study

[![Tests](https://github.com/Za1ed7/asymcrypt/actions/workflows/tests.yml/badge.svg)](https://github.com/Za1ed7/asymcrypt/actions/workflows/tests.yml)
![CI Python](https://img.shields.io/badge/CI%20Python-3.12-blue?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/Za1ed7/asymcrypt?label=license)](https://github.com/Za1ed7/asymcrypt/blob/main/LICENSE)

**Primary Developer:** `Za1ed7`
**Project type:** Academic cryptography demonstrator
**Language:** Python
**Interface shown in the original project:** Tkinter

AsymCrypt is an educational project that places two asymmetric-cryptography demonstrations side by side: RSA and elliptic-curve arithmetic. The desktop interface shown in the project evidence includes separate RSA and ECC tabs, key-generation controls, text encryption/decryption fields, and elapsed-time labels.

> **Security notice:** This repository documents an educational implementation. It is not a secure cryptographic library and must not be used to protect real messages, files, credentials, or production systems. The source review identifies fundamental algorithm and parameter problems, particularly in the ECC section.

## Project scope

- Generate and display an RSA key pair with a nominal 3072-bit modulus.
- Demonstrate raw RSA encryption/decryption over individual characters.
- Demonstrate custom elliptic-curve point arithmetic and an ECC-style message-masking flow.
- Compare recorded key-generation, encryption, and decryption timings.
- Review implementation choices against basic cryptographic engineering expectations.

## Repository layout

```text
asymcrypt/
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   └── asymcrypt_reference.py
├── tests/
│   └── test_source_findings.py
└── docs/
    ├── architecture.md
    ├── benchmark-results.csv
    ├── implementation-notes.md
    ├── security-review.md
    ├── source-provenance.md
    └── evidence/
        ├── 01-rsa-interface.png
        ├── 02-ecc-interface.png
        ├── 03-benchmark-table.png
        ├── 04-rsa-and-curve-code.png
        └── 05-ecc-code.png
```

## Benchmark summary from the source report

| Input length | RSA encryption | ECC encryption | RSA decryption | ECC decryption |
|---:|---:|---:|---:|---:|
| 10 characters | 0.0032 s | 0.0147 s | 0.6034 s | 0.0065 s |
| 100 characters | 0.0155 s | 0.0310 s | 6.0225 s | 0.0088 s |
| 1,000 characters | 0.0853 s | 0.0690 s | 12.2546 s | 0.0102 s |
| 10,000 characters | 1.2504 s | 0.4744 s | 21.8469 s | 0.0590 s |

In the reported measurements, RSA encryption is faster for the shortest inputs (10 and 100 characters). As the input grows, RSA encryption slows and ECC becomes faster at 1,000 and 10,000 characters. ECC also has lower recorded key-generation and decryption times in all four rows. These are source-report measurements, not independently reproduced benchmarks; hardware details, repeat counts, and statistical variation were not supplied.

## Running the reference module

Python 3.10+ is recommended. Install the dependency:

```bash
python -m pip install -r requirements.txt
```

Run the reference module:

```bash
python -m src.asymcrypt_reference
```

The Tkinter GUI is documented by the supplied screenshots. The checked-in Python file is a cleaned, core-function transcription of the report's appendix, not a verified production application. Some original GUI wiring is omitted from this reference module.

## Documentation

- [Architecture](docs/architecture.md)
- [Implementation notes](docs/implementation-notes.md)
- [Security review](docs/security-review.md)
- [Benchmark data](docs/benchmark-results.csv)
- [Source provenance](docs/source-provenance.md)

## Limitations

This project is useful for studying the difference between textbook RSA and elliptic-curve arithmetic, and for discussing why cryptographic code requires careful parameter validation, secure randomness, padding, key derivation, and authenticated encryption. It is deliberately presented as a learning artifact rather than an endorsed security tool.
