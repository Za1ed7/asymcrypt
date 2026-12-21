# Implementation Notes

## Technologies

- Python
- Tkinter / ttk for the desktop interface shown in the report
- SymPy for prime testing
- `random` and `os.urandom` for the different random values used in the original routines
- `time.time()` for the displayed operation timers

## RSA implementation

The report describes RSA with a 3072-bit modulus and exponent `65537`. The source listing generates two 1536-bit prime candidates, calculates the Euler totient, and obtains the private exponent using modular inversion.

The message is processed one character at a time with raw modular exponentiation. No RSA-OAEP or other encoding/padding is applied.

## ECC implementation

The source listing sets `p = 2**255 - 19`, `a = -1`, and `b = 1`, then supplies a fixed two-coordinate base point. Point addition and scalar multiplication are implemented directly in Python. Ephemeral scalars are generated from `os.urandom`.

The report's conceptual description and its source code are not fully consistent: the implementation is not a standard Curve25519/X25519 routine. See the security review for the mathematical check and resulting limitations.

## Benchmark interpretation paragraph

The corrected interpretation of the recorded encryption measurements is:

> For short inputs (10 and 100 characters), RSA has the lower measured encryption time. As the input length increases, RSA's encryption time grows more rapidly; in this set of measurements ECC becomes faster at 1,000 and 10,000 characters. ECC also records substantially lower key-generation and decryption times across all tested input lengths. These results describe this particular implementation and test run only, and should not be generalized to standard RSA and Curve25519 libraries.

The report provides a single set of measurements for each message length and does not specify enough hardware or repeated-run details to establish a controlled benchmark.
