import unittest
from textwrap import dedent

from day03 import parse_lines, part_one, part_two


class TestDay03(unittest.TestCase):
    example = dedent("""\
        #...#
        .....
        .....
        .....
        #...#""")

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        tests = [
            (self.example, 1),
            (
                dedent("""\
                    #...#
                    .....
                    .##..
                    .##..
                    ....."""),
                1,
            ),
            (
                dedent("""\
                    #.###
                    .##.#
                    ##.##
                    .#.#.
                    .##.#"""),
                1,
            ),
        ]
        for grid, expected in tests:
            with self.subTest(grid=grid):
                self.assertEqual(part_one(grid.splitlines()), expected)

    def test_part_two(self):
        tests = [
            (self.example, 1),
            (
                dedent("""\
                    .#...
                    ....#
                    .....
                    #....
                    ...#."""),
                1,
            ),
            (
                dedent("""\
                    #.###
                    .##.#
                    ##.##
                    .#.#.
                    .##.#"""),
                5,
            ),
            (
                dedent("""\
                    #######
                    #######
                    #######
                    #######
                    #######
                    #######
                    #######
                    """),
                196,
            ),
        ]
        for grid, expected in tests:
            with self.subTest(grid=grid):
                self.assertEqual(part_two(grid.splitlines()), expected)


if __name__ == "__main__":
    unittest.main()
