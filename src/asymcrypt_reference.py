"""
AsymCrypt educational reference implementation.

This file reconstructs the core RSA and elliptic-curve arithmetic routines
shown in the original academic appendix. It is intentionally preserved as
an educational case study, not as production cryptographic software.

IMPORTANT:
- RSA uses raw textbook RSA per character (no OAEP/PSS padding).
- Prime candidates are generated with Python's non-cryptographic `random`.
- The ECC parameter set in the source does not match the standard Curve25519.
- The configured ECC base point does not satisfy the configured curve equation.
- Do not use this code to protect real data.
"""

from __future__ import annotations

import os
import random
from typing import Iterable, Sequence

import sympy


RSA_PUBLIC_EXPONENT = 65537
ECC_FIELD = 2**255 - 19
ECC_A = -1
ECC_B = 1
ECC_BASE_POINT = (
    9,
    14781619447589544791020593568409986887264606134616475288964881837755586237401,
)


def random_prime(bits: int) -> int:
    """Generate a prime candidate using the method shown in the report."""
    if bits < 2:
        raise ValueError("bits must be >= 2")

    while True:
        candidate = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if sympy.isprime(candidate) and candidate.bit_length() == bits:
            return candidate


def generate_rsa_keys() -> tuple[tuple[int, int], tuple[int, int]]:
    """Generate a 3072-bit textbook RSA key pair as in the source listing."""
    while True:
        p = random_prime(1536)
        q = random_prime(1536)
        if p == q:
            continue

        n = p * q
        if n.bit_length() != 3072:
            continue

        phi = (p - 1) * (q - 1)
        e = RSA_PUBLIC_EXPONENT
        if __import__("math").gcd(e, phi) != 1:
            continue

        d = pow(e, -1, phi)
        return (e, n), (d, n)


def encrypt_rsa(message: str, public_key: tuple[int, int]) -> list[int]:
    """Apply raw RSA independently to each Unicode code point."""
    e, n = public_key
    return [pow(ord(char), e, n) for char in message]


def decrypt_rsa(
    encrypted_message: Iterable[int], private_key: tuple[int, int]
) -> str:
    """Reverse the per-character raw RSA transformation."""
    d, n = private_key
    return "".join(chr(pow(value, d, n)) for value in encrypted_message)


def ecc_point_addition(
    point_p: tuple[int, int],
    point_q: tuple[int, int],
    a: int = ECC_A,
    field: int = ECC_FIELD,
) -> tuple[int, int]:
    """
    Short-Weierstrass point addition copied from the educational listing.

    This routine omits important exceptional cases (point at infinity,
    inverse points, and zero denominators); see docs/security-review.md.
    """
    if point_p == point_q:
        denominator = (2 * point_p[1]) % field
        slope = (3 * point_p[0] ** 2 + a) * pow(denominator, -1, field) % field
    else:
        denominator = (point_q[0] - point_p[0]) % field
        slope = (
            (point_q[1] - point_p[1])
            * pow(denominator, -1, field)
            % field
        )

    x_result = (slope**2 - point_p[0] - point_q[0]) % field
    y_result = (slope * (point_p[0] - x_result) - point_p[1]) % field
    return x_result, y_result


def ecc_scalar_multiply(
    point: tuple[int, int],
    scalar: int,
    a: int = ECC_A,
    field: int = ECC_FIELD,
) -> tuple[int, int] | None:
    """Double-and-add scalar multiplication from the source listing."""
    result = None
    addend = point

    while scalar:
        if scalar & 1:
            result = addend if result is None else ecc_point_addition(result, addend, a, field)
        addend = ecc_point_addition(addend, addend, a, field)
        scalar >>= 1

    return result


def generate_ecc_keys() -> tuple[int, tuple[int, int] | None]:
    """Generate the scalar/public-point pair using the parameters in the report."""
    private_scalar = int.from_bytes(os.urandom(32), "big") % (ECC_FIELD - 1)
    public_point = ecc_scalar_multiply(ECC_BASE_POINT, private_scalar)
    return private_scalar, public_point


def ecc_encrypt(
    message: str,
    public_key: tuple[int, int],
    *,
    ephemeral_scalar: int | None = None,
) -> tuple[tuple[int, int] | None, list[int]]:
    """
    Apply the educational ECC-style masking procedure from the source listing.

    The output is a demonstration format, not a standardized ECIES envelope.
    """
    scalar = ephemeral_scalar
    if scalar is None:
        scalar = int.from_bytes(os.urandom(32), "big") % (ECC_FIELD - 1)

    c1 = ecc_scalar_multiply(ECC_BASE_POINT, scalar)
    shared_point = ecc_scalar_multiply(public_key, scalar)
    if shared_point is None:
        raise ValueError("The calculated shared point is the identity")

    shared_secret_x = shared_point[0]
    message_values = [ord(char) for char in message]
    c2 = [(value * shared_secret_x) % ECC_FIELD for value in message_values]
    return c1, c2


def ecc_decrypt(
    c1: tuple[int, int],
    c2: Sequence[int],
    private_scalar: int,
) -> str:
    """Reverse the educational ECC-style masking operation."""
    shared_point = ecc_scalar_multiply(c1, private_scalar)
    if shared_point is None:
        raise ValueError("The calculated shared point is the identity")

    shared_secret_x = shared_point[0]
    inverse_secret = pow(shared_secret_x, -1, ECC_FIELD)
    return "".join(
        chr((value * inverse_secret) % ECC_FIELD)
        for value in c2
    )


def configured_base_point_is_on_curve() -> bool:
    """Check whether the source's configured G satisfies y^2=x^3+a*x+b."""
    x_value, y_value = ECC_BASE_POINT
    left = pow(y_value, 2, ECC_FIELD)
    right = (pow(x_value, 3, ECC_FIELD) + ECC_A * x_value + ECC_B) % ECC_FIELD
    return left == right


if __name__ == "__main__":
    print("AsymCrypt educational reference module")
    print(f"Configured ECC base point valid for configured curve: {configured_base_point_is_on_curve()}")
    print("See README.md and docs/security-review.md before running any cryptographic demo.")
