# Architecture

## Application structure shown in the report

The original desktop application is organized as a Tkinter notebook with two tabs:

- **RSA:** create a key pair, encrypt text, decrypt the displayed ciphertext, and show elapsed times.
- **ECC:** create a scalar/public-point pair, run the ECC-style encryption/decryption demonstration, and show elapsed times.

The report's screenshots show both tabs, long key values, ciphertext output, and operation timers. Public evidence screenshots in this repository retain the application layout but redact the displayed key material.

## RSA flow

1. Generate two prime candidates, `p` and `q`.
2. Compute `n = p*q` and `phi(n) = (p-1)*(q-1)`.
3. Use public exponent `e = 65537` and calculate the modular inverse `d`.
4. Convert each character to its ordinal value and apply `c = m^e mod n`.
5. Recover each character with `m = c^d mod n`.

This is textbook RSA applied character by character. It is not equivalent to a modern padded RSA encryption scheme.

## ECC-style flow

The appendix defines a finite field, a short-Weierstrass-style point-addition routine, scalar multiplication by double-and-add, and an ephemeral scalar for each encryption. It produces `C1 = k*G` and masks each character with the x-coordinate of a calculated shared point.

Although the report labels this implementation Curve25519, the code uses custom short-Weierstrass equations and a configured base point that does not satisfy the configured curve equation. Therefore it must not be described as a valid Curve25519 implementation.
