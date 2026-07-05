import unittest

from string_utils import capitalize, is_palindrome, reverse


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


class TestIsPalindrome(unittest.TestCase):
    def test_palindrome_returns_true(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_non_palindrome_returns_false(self):
        self.assertFalse(is_palindrome("hello"))

    def test_is_case_insensitive(self):
        self.assertTrue(is_palindrome("Racecar"))

    def test_empty_string_is_a_palindrome(self):
        self.assertTrue(is_palindrome(""))


if __name__ == "__main__":
    unittest.main()
