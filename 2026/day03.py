import functools
import re
from dataclasses import dataclass, field
from functools import cache
from itertools import product
from typing import Any

from CharacterGrid import CharacterGrid
from util import Point2D


def parse_lines(lines: list[str]) -> CharacterGrid:
    return CharacterGrid.from_lines(lines)


def part_one(lines) -> int:
    grid = parse_lines(lines)
    rects = 0
    # for every character, enumerate all the horizontal segments it makes
    #   for each segment, sweep down and enumerate all the rectangles it makes
    filtered_map = CharacterGrid({pt: c for pt, c in grid.map.items() if c == "#"})
    for x, y in filtered_map.map:
        print(f"checking ({x}, {y})")
        x2_candidates = [xx for (xx, yy) in filtered_map.map if yy == y and xx > x]
        y1_candidates = [yy for (xx, yy) in filtered_map.map if xx == x and yy > y]

        print(f"  x2_candidates: {x2_candidates}")
        print(f"  y1_candidates: {y1_candidates}")
        for x2, y2 in product(x2_candidates, y1_candidates):
            if (x2, y2) in filtered_map.map:
                if (x2 - x) != (y2 - y):
                    # print(f"  ({x2}, {y2}) is not a square with ({x}, {y})")
                    continue

                # print(f"found square: ({x}, {y}) to ({x2}, {y2})")
                rects += 1
            # else:
            #     print(f"  ({x2}, {y2}) not in filtered_map")

    # grid.render()
    print(f"found {rects} rectangles")
    return rects


def part_two(lines) -> int:
    parse_lines(lines)
    total = 0
    return total


def main() -> None:
    with open("day03_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
