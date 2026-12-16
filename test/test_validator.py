import unittest

from validator import validate_email, validate_phone, validate_snils


class TestValidator(unittest.TestCase):
    def test_validate_email(self):
        self.assertTrue(validate_email("test@example.com"))
        self.assertFalse(validate_email("invalid"))

    def test_validate_phone(self):
        for value in ("+79991234567", "79991234567", "+7 999 123-45-67"):
            with self.subTest(value=value):
                self.assertTrue(validate_phone(value))

    def test_invalid_phone(self):
        for value in ("89991234567", "+7999123", "+799912345678",
                      "+79991234567\n", "79991X34567", ""):
            with self.subTest(value=value):
                self.assertFalse(validate_phone(value))

    def test_validate_snils(self):
        self.assertTrue(validate_snils("11223344595"))
        self.assertTrue(validate_snils("001-001-999 65"))

    def test_invalid_snils(self):
        for value in ("123", "123456789012", "abcdefghijk",
                      "11223344500", "001-001-999 32"):
            with self.subTest(value=value):
                self.assertFalse(validate_snils(value))

    def test_snils_boundary(self):
        self.assertTrue(validate_snils("92000001099"))
        self.assertTrue(validate_snils("92000001100"))
        self.assertTrue(validate_snils("92000002000"))
        self.assertTrue(validate_snils("93000000004"))


if __name__ == "__main__":
    unittest.main()
