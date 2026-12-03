import functools
import itertools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any



def parse_lines(lines: list[str]) -> Any:
    return [c for c in lines[0]]


def part_one(lines) -> int:
    lines = parse_lines(lines)
    trackloop ="roygbv"
    track_iterator = itertools.cycle([c for c in trackloop])
    distance = 0
    pos = next(track_iterator)
    for dest in lines:
        while True:
            distance += 1
            pos = next(track_iterator)
            if pos == dest:
                break
    return distance


def part_two(lines) -> int:
    lines = parse_lines(lines)
    total = 0
    return total


def main() -> None:
    with open("day02_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()

