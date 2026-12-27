import unittest
from textwrap import dedent

from day07 import parse_lines, part_one, part_two


class TestDay07(unittest.TestCase):
    example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        result = part_one(self.example.splitlines())
        self.assertEqual(result, (10185, 13797))

    def test_chain_to_seq(self):
        from day07 import chain_to_seq

        chain = [("A", "B"), ("B", "C"), ("C", "D")]
        seq = chain_to_seq(chain)
        self.assertEqual(seq, ["A", "B", "C", "D"])

        chain = [("A", "B"), ("C", "B"), ("C", "D")]
        seq = chain_to_seq(chain)
        self.assertEqual(seq, ["A", "B", "C", "D"])

    def test_part_two(self):
        # p2_example = self.example + "\nE is +2,-2 from X"
        # result = part_two(p2_example.splitlines())
        # self.assertEqual(result, (10377, 13890))

        # p2_example = self.example + "\nF is between E and X"
        # result = part_two(p2_example.splitlines())
        # self.assertEqual(result, (9541, 13746))

        # p2_example = self.example + "\nF is between X and E"
        # result = part_two(p2_example.splitlines())
        # self.assertEqual(result, (9541, 13746))

        # this is wrong, it's not fully specified
        # e = dedent("""\
        # A is at 0,0
        # E is at 1000,1000
        # B is between A and C
        # D is between C and E
        # X is +0,-0 from C
        # """)
        # result = part_two(e.splitlines())
        # self.assertEqual(result, (500, 500))

        e = dedent("""\
        A is at 0,0
        D is at 300,0
        B is between A and C
        C is between B and D
        X is +0,-0 from B
        """)
        result = part_two(e.splitlines())
        self.assertEqual(result, (100, 0))

        e = dedent("""\
        A is at 0,0
        D is at 300,0
        B is between C and A
        C is between B and D
        X is +0,-0 from B
        """)
        result = part_two(e.splitlines())
        self.assertEqual(result, (100, 0))

        e = dedent("""\
        A is at 0,0
        B is between A and C
        C is +100,+0 from B
        X is +0,-0 from B
        """)
        result = part_two(e.splitlines())
        self.assertEqual(result, (100, 0))

        # e = dedent("""\
        # A is at 0,0
        # D is at 300,0
        # B is between A and C
        # C is between B and D
        # X is +0,-0 from B
        # """)
        # result = part_two(e.splitlines())
        # self.assertEqual(result, (100, 0))

        # e = dedent("""\
        # A is at 0,0
        # D is at 750,750
        # B is between A and X
        # D is between X and E
        # """)
        # result = part_two(e.splitlines())
        # self.assertEqual(result, (500, 500))

        # e = dedent("""\
        # A is at 0,0
        # E is at -1000,1000
        # B is between A and C
        # D is between C and E
        # D is between C and X
        # """)
        # result = part_two(e.splitlines())
        # self.assertEqual(result, (-1000, 1000))


if __name__ == "__main__":
    unittest.main()
