import unittest

from day06 import get_transform, parse_lines, part_one, part_two, translate_point


class TestDay06(unittest.TestCase):
    example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        result = part_one(self.example.splitlines())
        self.assertEqual(result, 6)

    def test_part_two(self):
        # result = part_two(self.example.splitlines())
        M = get_transform((0, 1), (2, 0), (0, 2), (11, 20), (10, 22), (12, 20))
        self.assertEqual(translate_point(M, (0, 1)), (11, 20))
        self.assertEqual(translate_point(M, (2, 0)), (10, 22))
        self.assertEqual(translate_point(M, (0, 2)), (12, 20))
        self.assertEqual(translate_point(M, (2, 2)), (12, 22))


if __name__ == "__main__":
    unittest.main()
