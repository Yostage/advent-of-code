import unittest

from day06 import parse_lines, part_one, part_two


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
        # self.assertEqual(result, xx)

    def test_part_two(self):
        result = part_two(self.example.splitlines())
        # self.assertEqual(result, xx)


if __name__ == "__main__":
    unittest.main()
