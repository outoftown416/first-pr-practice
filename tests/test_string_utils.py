import unittest

from string_utils import capitalize, reverse


class TestCapitalize(unittest.TestCase):
    def test_capitalizes_first_letter(self):
        self.assertEqual(capitalize("hello"), "Hello")

    def test_empty_string(self):
        self.assertEqual(capitalize(""), "")


class TestReverse(unittest.TestCase):
    def test_reverses_string(self):
        self.assertEqual(reverse("hello"), "olleh")

    def test_empty_string(self):
        self.assertEqual(reverse(""), "")


if __name__ == "__main__":
    unittest.main()
