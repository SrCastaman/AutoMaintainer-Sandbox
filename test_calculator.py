import unittest

from calculator import subtract


class SubtractionTests(unittest.TestCase):
    def test_subtract(self):
        for left, right, expected in ((5, 2, 3), (5, 0, 5), (2, 5, -3), (0, 0, 0)):
            with self.subTest(left=left, right=right):
                self.assertEqual(subtract(left, right), expected)
