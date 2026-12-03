from collections import Counter
import functools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    return [int(line) for line in lines]


def part_one(lines) -> int:
    lines = parse_lines(lines)
    
    counts = Counter(lines)
    top_3_ranks = sorted(counts.values(), reverse=True)[:3]
    print(f"Top 3 ranks: {top_3_ranks}")
    top_3_values = [value for value, count in counts.items() if count in top_3_ranks]
    print(f"Top 3 values: {top_3_values}")
    return functools.reduce(lambda x, y: x * y, top_3_values)


def part_two(lines) -> int:
    lines = parse_lines(lines)
    counts = Counter(lines)
    top_3_ranks = sorted(counts.values())[:3]
    print(f"Top 3 ranks: {top_3_ranks}")
    top_3_values = [value for value, count in counts.items() if count in top_3_ranks]
    print(f"Top 3 values: {top_3_values}")
    return functools.reduce(lambda x, y: x * y, top_3_values)


def main() -> None:
    with open("day01_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()

