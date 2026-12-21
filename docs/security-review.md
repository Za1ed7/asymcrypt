# Security Review

## Overall assessment

**Educational demonstration only - not suitable for real-world encryption.**

The project is valuable as an algorithm-comparison exercise, but the code contains fundamental issues that make its cryptographic output unsafe.

## Findings

### 1. RSA uses textbook encryption without padding

The implementation applies modular exponentiation to each character independently. This is deterministic and does not use a secure encoding scheme such as RSA-OAEP. Raw RSA is malleable and leaks structure; it must not be used for protecting messages.

### 2. RSA prime generation uses the non-cryptographic `random` module

The source calls `random.getrandbits()` to generate prime candidates. Python's general-purpose `random` generator is not designed for cryptographic key generation. Production key generation must use a vetted cryptographic library and its secure random source.

### 3. Private key material is exposed in the interface

The source code displays both public and private key values in the GUI and also prints the RSA public/private key pair to standard output. Private keys should never be displayed or logged in this way in a real application.

### 4. ECC is mislabeled as Curve25519

The source uses `p = 2**255 - 19`, `a = -1`, `b = 1` and a custom point-addition formula for a short-Weierstrass curve. Curve25519 is a specific Montgomery-curve construction; it is not implemented by simply using the prime `2**255 - 19` with these custom coefficients.

### 5. The configured ECC base point is not on the configured curve

For the configured short-Weierstrass equation:

`y^2 = x^3 + a*x + b (mod p)`

the hard-coded base point from the appendix fails the curve-equation check. The helper function `configured_base_point_is_on_curve()` returns `False` for the published parameters. Point multiplication using a point outside the curve does not provide a valid elliptic-curve group operation.

### 6. ECC masking is not a standardized encryption construction

The code derives a shared-point x-coordinate and multiplies each character value by it modulo the field. There is no standard KDF, authenticated-encryption layer, integrity tag, or standardized ECIES envelope. This does not provide a secure message-encryption scheme.

### 7. Point arithmetic does not cover exceptional cases

The point-addition routine does not correctly represent the point at infinity, does not robustly handle inverse points, and can fail when a denominator has no modular inverse. Public-point validation and subgroup checks are also absent.

### 8. Benchmark methodology is insufficient for general conclusions

The report provides one recorded timing per input size, does not document the test machine in sufficient detail, and does not show repeated runs or dispersion. The numbers are useful as a classroom observation, not as a reliable comparison of standard cryptographic implementations.

## Recommended direction

For a real application, use established cryptographic libraries and standards rather than implementing RSA or ECC primitives manually. A common design is authenticated hybrid encryption: use an established key-agreement protocol and KDF, then encrypt data with an authenticated symmetric cipher. Protect private keys, validate peer keys, and use reviewed protocol designs.

## Safe use

Use this repository to study the mathematics and to inspect implementation pitfalls. Do not use its RSA or ECC routines for confidential data, authentication, signatures, or production key exchange.
