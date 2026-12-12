import functools
import re
from dataclasses import dataclass, field
from functools import cache
from itertools import combinations, product
from typing import Any

from CharacterGrid import CharacterGrid
from util import Point2D, tuple2_add, tuple2_sub


def parse_lines(lines: list[str]) -> CharacterGrid:
    return CharacterGrid.from_lines(lines)


def part_one(lines) -> int:
    grid = parse_lines(lines)
    rects = 0
    # for every character, enumerate all the horizontal segments it makes
    #   for each segment, sweep down and enumerate all the rectangles it makes
    filtered_map = CharacterGrid({pt: c for pt, c in grid.map.items() if c == "#"})
    for x, y in filtered_map.map:
        # print(f"checking ({x}, {y})")
        x2_candidates = [xx for (xx, yy) in filtered_map.map if yy == y and xx > x]
        y1_candidates = [yy for (xx, yy) in filtered_map.map if xx == x and yy > y]

        # print(f"  x2_candidates: {x2_candidates}")
        # print(f"  y1_candidates: {y1_candidates}")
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
    grid = parse_lines(lines)
    total = 0
    filtered_map = CharacterGrid({pt: c for pt, c in grid.map.items() if c == "#"})
    # points = filtered_map.map.keys()
    rects = set()
    for p1, p2 in list(combinations(filtered_map.map.keys(), 2)):
        # print(f"checking {p1} and {p2}")
        vector = tuple2_sub(p2, p1)
        perp_vector = (-vector[1], vector[0])
        p3 = tuple2_add(p1, perp_vector)
        p4 = tuple2_add(p2, perp_vector)
        if p3 in filtered_map.map and p4 in filtered_map.map:
            # print(f"  found rectangle: {p1}, {p2}, {p3}, {p4}")
            rects.add(str(sorted([p1, p2, p3, p4])))
            # total += 1

    # for x1, y1 in points:
    # for x2, y2 in

    return len(rects)


def main() -> None:
    with open("day03_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
