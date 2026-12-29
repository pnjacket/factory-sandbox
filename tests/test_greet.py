import unittest

from greet import farewell, greet, welcome


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello, factory!")

    def test_farewell(self):
        self.assertEqual(farewell("factory"), "Goodbye, factory!")

    def test_welcome(self):
        self.assertEqual(welcome("factory"), "Welcome, factory!")


if __name__ == "__main__":
    unittest.main()
