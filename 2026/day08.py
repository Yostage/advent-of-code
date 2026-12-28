import functools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    return None


def part_one(lines) -> str:
    parse_lines(lines)
    total = ""
    return total


def part_two(lines) -> str:
    parse_lines(lines)
    total = ""
    return total


def main() -> None:
    with open("day08_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
