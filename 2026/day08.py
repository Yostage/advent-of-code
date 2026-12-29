import functools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    seed = re.search(r"Seed: (\w+)", lines[0]).group(1)
    password_start = int(re.search(r"Password start: (\d+)", lines[1]).group(1))
    password_length = int(re.search(r"Password length: (\d+)", lines[2]).group(1))

    return seed, password_start, password_length


def part_one(lines) -> str:
    (seed, start, length) = parse_lines(lines)
    step = 1
    data = seed
    while len(data) < start + length:
        chunk = data[step - 1 : -1 + step * 2][::-1]
        print(f"[{data}] + [{chunk}] = [{data + chunk}]")
        data += chunk
        step += 1
    return data[start - 1 : start + length - 1]


def part_two(lines) -> str:
    (seed, start, length) = parse_lines(lines)
    total = ""
    return total


def main() -> None:
    with open("day08_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
