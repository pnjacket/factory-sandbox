import os
import unittest
from unittest.mock import patch

from greet import cheers, congratulate, farewell, get_well, good_luck, good_night, greet, happy_new_year, thanks, welcome, where


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hi there, factory!!")

    def test_farewell(self):
        self.assertEqual(farewell("factory"), "Goodbye, factory!")

    def test_cheers(self):
        self.assertEqual(cheers("Ada"), "Cheers, Ada!")

    def test_good_night(self):
        self.assertEqual(good_night("factory"), "Good night, factory!")

    def test_thanks(self):
        self.assertEqual(thanks("Ada"), "Thank you, Ada!")

    def test_welcome(self):
        self.assertEqual(welcome("factory"), "Welcome, factory!")

    def test_congratulate(self):
        self.assertEqual(congratulate("Ada"), "Congratulations, Ada!")

    def test_good_luck(self):
        self.assertEqual(good_luck("Ada"), "Good luck, Ada!")

    def test_get_well(self):
        self.assertEqual(get_well("Ada"), "Get well soon, Ada!")

    def test_happy_new_year(self):
        self.assertEqual(happy_new_year("Ada"), "Happy new year, Ada!")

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
