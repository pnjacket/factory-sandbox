import unittest

from greet import farewell, greet, welcome, where


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello, factory!")

    def test_farewell(self):
        self.assertEqual(farewell("factory"), "Goodbye, factory!")

    def test_welcome(self):
        self.assertEqual(welcome("factory"), "Welcome, factory!")

    def test_where(self):
        self.assertEqual(where(), "local")


if __name__ == "__main__":
    unittest.main()
