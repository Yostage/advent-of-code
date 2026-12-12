import functools
import re
from dataclasses import dataclass, field
from functools import cache
from itertools import batched
from typing import Any

from CharacterGrid import CharacterGrid


def parse_lines(lines: list[str]) -> Any:
    return lines


def min_slices(code: str) -> int:
    def test_column(column: list[str]) -> bool:
        return len(set(column) - {"?"}) <= 1

    def test_slice(slicelen: int) -> bool:
        chunks = list(batched(code, slicelen))
        # if slicelen == 16:
        # print("\n".join("".join(chunk) for chunk in chunks))

        for i in range(len(chunks[0])):
            column = list(
                filter(None, [chunk[i] if i < len(chunk) else None for chunk in chunks])
            )
            if not test_column(column):
                return False

        # print("\n".join("".join(chunk) for chunk in chunks))
        return True

    for slicelen in range(1, len(code)):
        if test_slice(slicelen):
            return slicelen

    return len(code)


def part_one(lines) -> int:
    codes = parse_lines(lines)

    return sum([min_slices(code) for code in codes])


def part_two(lines) -> int:
    parse_lines(lines)
    code = "".join(lines)
    # print()
    # print(code)
    return min_slices(code)


def main() -> None:
    with open("day04_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
