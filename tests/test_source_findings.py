import unittest

from src.asymcrypt_reference import (
    ECC_A,
    ECC_B,
    ECC_BASE_POINT,
    ECC_FIELD,
    configured_base_point_is_on_curve,
    decrypt_rsa,
    encrypt_rsa,
)


class AsymCryptReferenceTests(unittest.TestCase):
    def test_textbook_rsa_demo_round_trip(self):
        # Small textbook RSA values used only for a deterministic unit test.
        public_key = (17, 3233)
        private_key = (2753, 3233)
        plaintext = "DSTU"
        ciphertext = encrypt_rsa(plaintext, public_key)
        self.assertEqual(decrypt_rsa(ciphertext, private_key), plaintext)

    def test_report_ecc_base_point_fails_declared_curve_equation(self):
        x_value, y_value = ECC_BASE_POINT
        lhs = pow(y_value, 2, ECC_FIELD)
        rhs = (pow(x_value, 3, ECC_FIELD) + ECC_A * x_value + ECC_B) % ECC_FIELD
        self.assertNotEqual(lhs, rhs)
        self.assertFalse(configured_base_point_is_on_curve())


if __name__ == "__main__":
    unittest.main()
