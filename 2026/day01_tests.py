import unittest

from day01 import parse_lines, part_one, part_two


class TestDay01(unittest.TestCase):
    example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        result = part_one(self.example.splitlines())
        self.assertEqual(result, 186276)

    def test_part_two(self):
        result = part_two(self.example.splitlines())
        self.assertEqual(result, 193050)


if __name__ == "__main__":
    unittest.main()

