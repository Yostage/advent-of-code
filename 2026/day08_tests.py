import unittest

from day08 import (
    index_to_step_and_offset,
    parse_lines,
    part_one,
    part_two,
    step_and_offset_to_source_index,
)


class TestDay08(unittest.TestCase):
    example = """Seed: abcde
Password start: 60
Password length: 8"""

    def test_parse_lines(self):
        parse_lines(self.example.splitlines())

    def test_part_one(self):
        return
        # result = part_one(self.example.splitlines())
        # self.assertEqual(result, "dceacbed")

    def test_step_and_offset_to_source_index(self):
        for i in range(5):
            for k in range(i):
                print(f"{i},{k}: {step_and_offset_to_source_index(i, k)}")
        self.assertEqual(step_and_offset_to_source_index(0, 0), 0)
        self.assertEqual(step_and_offset_to_source_index(1, 0), 2)
        self.assertEqual(step_and_offset_to_source_index(1, 1), 1)
        self.assertEqual(step_and_offset_to_source_index(2, 0), 4)
        self.assertEqual(step_and_offset_to_source_index(2, 1), 3)
        self.assertEqual(step_and_offset_to_source_index(2, 2), 2)
        self.assertEqual(step_and_offset_to_source_index(3, 0), 6)
        self.assertEqual(step_and_offset_to_source_index(3, 1), 5)
        self.assertEqual(step_and_offset_to_source_index(3, 2), 4)
        self.assertEqual(step_and_offset_to_source_index(3, 3), 3)

    def test_index_to_step(self):
        for i in range(32):
            print(f"{i}: {index_to_step_and_offset(i, 8)}")
        self.assertEqual(index_to_step_and_offset(0, 8), (None, 0))
        self.assertEqual(index_to_step_and_offset(7, 8), (None, 7))
        self.assertEqual(index_to_step_and_offset(8, 8), (0, 0))
        self.assertEqual(index_to_step_and_offset(9, 8), (1, 0))
        self.assertEqual(index_to_step_and_offset(10, 8), (1, 1))
        self.assertEqual(index_to_step_and_offset(11, 8), (2, 0))

    def test_part_two(self):
        # return
        result = part_two(self.example.splitlines())
        self.assertEqual(result, "edebcaac")


if __name__ == "__main__":
    unittest.main()
