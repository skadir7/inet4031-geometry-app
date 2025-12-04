import unittest
import sphere
import math

class sphereTest(unittest.TestCase):

    def test_volume1(self):
        assert(round(sphere.volume(1), 5) == round((4/3) * math.pi * 1 * 1 * 1, 5))

    def test_volume2(self):
        assert(round(sphere.volume(2), 5) == round((4/3) * math.pi * 2 * 2 * 2, 5))

    def test_volume3(self):
        assert(round(sphere.volume(3), 5) == round((4/3) * math.pi * 3 * 3 * 3, 5))

if __name__ == '__main__':
    unittest.main()
