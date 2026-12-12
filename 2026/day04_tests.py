import unittest

from day04 import parse_lines, part_one, part_two


class TestDay04(unittest.TestCase):
    example = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

    example2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        result = part_one(self.example.splitlines())
        self.assertEqual(result, 16)

    def test_part_two(self):
        result = part_two(self.example2.splitlines())
        self.assertEqual(result, 16)


if __name__ == "__main__":
    unittest.main()
