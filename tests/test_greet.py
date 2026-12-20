import unittest

from greet import farewell, greet


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello, factory!")

    def test_farewell(self):
        self.assertEqual(farewell("factory"), "See you later, factory!")


if __name__ == "__main__":
    unittest.main()
