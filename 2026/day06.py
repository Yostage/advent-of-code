import functools
import re
from collections import defaultdict, deque
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    def parse_line(line: str) -> Any:
        (l, r) = line.split("-")
        return (l, r.split(","))

    return [parse_line(line) for line in lines]


def part_one(lines) -> int:
    lines = parse_lines(lines)
    edgelist = defaultdict(set)
    for line in lines:
        (l, rs) = line
        for r in rs:
            edgelist[l].add(r)
            edgelist[r].add(l)
    # heights = defaultdict(lambda: int(1e9))
    heights = {}
    this_level = 0
    while len(heights) < len(edgelist):
        this_level += 1
        for node, edges in edgelist.items():
            if heights.get(node, int(1e9)) < this_level:
                continue
            higher_edges = [e for e in edges if heights.get(e, int(1e9)) >= this_level]
            if len(higher_edges) < 4:
                heights[node] = this_level
                print(f"Setting {node} to {this_level} because of {higher_edges}")
        print(
            f"pass {this_level}, {len(heights)} labeled vs {len(edgelist)} nodes",
        )

    return int(max(heights, key=heights.get))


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
