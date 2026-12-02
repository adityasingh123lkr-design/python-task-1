"""Unit tests for all Task 1 Python assignment programs."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from level_01_basic.q01_hello_world import main as hello_main
from level_01_basic.q02_add_two_numbers import add_numbers
from level_01_basic.q09_celsius_to_fahrenheit import celsius_to_fahrenheit
from level_02_conditionals.q11_positive_negative_zero import check_number_sign
from level_02_conditionals.q12_leap_year import is_leap_year
from level_02_conditionals.q13_grade_calculator import calculate_grade
from level_03_loops.q18_factorial import factorial
from level_03_loops.q25_prime_check import is_prime
from level_05_strings.q32_string_palindrome import is_palindrome
from level_06_lists.q38_remove_duplicates import remove_duplicates
from level_07_functions.q43_gcd_function import gcd
from level_08_dicts_tuples.q47_char_frequency import char_frequency
from level_09_file_handling.q51_write_text_file import write_to_file
from level_10_exceptions.q56_division_by_zero import safe_divide


class TestTask1(unittest.TestCase):
    def test_q01_hello_world(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            hello_main()
        self.assertEqual(buf.getvalue().strip(), "Hello, World!")

    def test_q02_add_numbers(self) -> None:
        self.assertEqual(add_numbers(3, 5), 8)
        self.assertAlmostEqual(add_numbers(-2.5, 4.0), 1.5)

    def test_q09_celsius_to_fahrenheit(self) -> None:
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40.0)

    def test_q11_check_number_sign(self) -> None:
        self.assertEqual(check_number_sign(10), "Positive")
        self.assertEqual(check_number_sign(-5), "Negative")
        self.assertEqual(check_number_sign(0), "Zero")

    def test_q12_is_leap_year(self) -> None:
        self.assertTrue(is_leap_year(2024))
        self.assertTrue(is_leap_year(2000))
        self.assertFalse(is_leap_year(1900))
        self.assertFalse(is_leap_year(2023))

    def test_q13_calculate_grade(self) -> None:
        self.assertEqual(calculate_grade(95), "A+")
        self.assertEqual(calculate_grade(82), "A")
        self.assertEqual(calculate_grade(74), "B")
        self.assertEqual(calculate_grade(63), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(35), "F")
        with self.assertRaises(ValueError):
            calculate_grade(105)

    def test_q18_factorial(self) -> None:
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_q25_is_prime(self) -> None:
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(29))
        self.assertFalse(is_prime(15))

    def test_q32_is_palindrome(self) -> None:
        self.assertTrue(is_palindrome("Racecar"))
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(is_palindrome("Python"))

    def test_q38_remove_duplicates(self) -> None:
        self.assertEqual(remove_duplicates([1, 2, 2, 3, 1, 4]), [1, 2, 3, 4])
        self.assertEqual(remove_duplicates([]), [])

    def test_q43_gcd(self) -> None:
        self.assertEqual(gcd(48, 18), 6)
        self.assertEqual(gcd(0, 7), 7)
        self.assertEqual(gcd(-24, 36), 12)

    def test_q47_char_frequency(self) -> None:
        self.assertEqual(char_frequency("hello"), {"h": 1, "e": 1, "l": 2, "o": 1})
        self.assertEqual(char_frequency(""), {})

    def test_q51_write_to_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "note.txt"
            write_to_file(target, "Hello file handling!")
            self.assertTrue(target.exists())
            self.assertEqual(target.read_text(encoding="utf-8"), "Hello file handling!")

    def test_q56_safe_divide(self) -> None:
        self.assertEqual(safe_divide(10, 2), 5.0)
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertIsNone(safe_divide(10, 0))
        self.assertIn("Cannot divide by zero", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
