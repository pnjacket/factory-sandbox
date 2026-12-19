import unittest

from greet import greet, shout


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("factory"), "Hello, factory!")

    def test_shout(self):
        self.assertEqual(shout("Ada"), "HELLO, ADA!")

    def test_shout_empty(self):
        self.assertEqual(shout(""), "HELLO, !")


if __name__ == "__main__":
    unittest.main()
