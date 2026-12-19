import unittest

from greet import greet, greet_all


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello, factory!")

    def test_greet_all(self):
        self.assertEqual(greet_all(["a", "b"]), ["Hello, a!", "Hello, b!"])
        self.assertEqual(greet_all([]), [])


if __name__ == "__main__":
    unittest.main()
