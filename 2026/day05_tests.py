import unittest

from day05 import parse_lines, part_one, part_two


class TestDay05(unittest.TestCase):
    example = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

    def test_parse_lines(self):
        print(parse_lines(self.example.splitlines()))

    def test_part_one(self):
        result = part_one(self.example.splitlines())
        self.assertEqual(result, 4268)

    def test_part_two(self):
        result = part_two(self.example.splitlines())
        self.assertEqual(result, 35332647)


if __name__ == "__main__":
    unittest.main()
