import functools
import re
from collections import deque
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    return None


def part_one(lines) -> int:
    parse_lines(lines)
    total = 0
    d = deque()
    d.extendleft(lines[0])
    return total


def part_two(lines) -> int:
    parse_lines(lines)
    total = 0
    return total


def main() -> None:
    with open("day06_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
