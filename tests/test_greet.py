import os
import unittest
from unittest.mock import patch

from greet import farewell, greet, thanks, welcome, where


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello there, factory!!")

    def test_farewell(self):
        self.assertEqual(farewell("factory"), "Goodbye, factory!")

    def test_thanks(self):
        self.assertEqual(thanks("Ada"), "Thank you, Ada!")

    def test_welcome(self):
        self.assertEqual(welcome("factory"), "Welcome, factory!")

    def test_where(self):
        with patch.dict("os.environ", {"CI": "true"}):
            self.assertEqual(where(), "ci")
        with patch.dict("os.environ", {"CI": ""}):
            self.assertEqual(where(), "local")
        with patch.dict("os.environ"):
            os.environ.pop("CI", None)
            self.assertEqual(where(), "local")


if __name__ == "__main__":
    unittest.main()
