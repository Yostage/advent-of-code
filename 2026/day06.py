import functools
import math
import re
from collections import defaultdict, deque
from dataclasses import dataclass, field
from functools import cache
from typing import Any

import numpy as np

from CharacterGrid import CharacterGrid, Directions
from util import Point2D, tuple2_add, tuple2_scalar_mul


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
                # print(f"Setting {node} to {this_level} because of {higher_edges}")
        # print(
        #     f"pass {this_level}, {len(heights)} labeled vs {len(edgelist)} nodes",
        # )

    return int(max(heights, key=lambda node: heights[node]))


def part_two(lines) -> Point2D:
    lines = parse_lines(lines)
    edgelist = defaultdict(set)
    for line in lines:
        (l, rs) = line
        for r in rs:
            edgelist[l].add(r)
            edgelist[r].add(l)
    # lay our nodes down in an actual grid
    map: dict[Point2D, str] = {}
    # grid = CharacterGrid()
    # the first corner goes at 0,0
    # one of it's edges goes at 0,1
    # the other goes at 1,0
    # from there, we can fill out the whole grid.

    unplaced_points = set(edgelist.keys())
    placed_points = set()
    square_side_len = int(math.sqrt(len(edgelist)))
    assert square_side_len * square_side_len == len(edgelist)

    to_visit = deque()

    def place(light: str, point):
        map[point] = light
        placed_points.add(light)
        unplaced_points.remove(light)

    def visit(point):
        print(f"visiting {point}")
        if point == (0, 0):
            # just choose an arbitrary corner
            first_corner = next(x for x in unplaced_points if len(edgelist[x]) == 2)

            # corner = next(iter(unplaced_points) if unplaced_points else None)
            place(first_corner, point)
            print(f"Placed first corner {first_corner} at {point}")
            return
        if point == (0, 1):
            # we don't know which adjacency to pick, so we pick the first one
            first_corner = map[(0, 0)]
            first_edge = next(iter(edgelist[first_corner]))
            place(first_edge, point)
            print(f"Placed first edge {first_edge} at {point}")
            return
        # if both our left and up are placed, then we must be their shared adjaency
        # if just our up is placed or just our left is placed, we must be the
        #   single remaining unplaced adjacency for it.
        # otherwise i guess i don't know what case this is.
        left = tuple2_add(point, Directions.LEFT)
        up = tuple2_add(point, Directions.UP)

        if (left in map) and (up in map):
            left_cell = map[left]
            up_cell = map[up]
            shared = edgelist[left_cell] & edgelist[up_cell]
            unplaced = shared - placed_points
            assert len(unplaced) == 1
            # if unplaced:
            chosen = next(iter(unplaced))
            place(chosen, point)
            print(f"Placed shared adjacency {chosen} at {point}")
            return
        if left in map:
            left_cell = map[left]
            unplaced = edgelist[left_cell] - placed_points
            assert len(unplaced) == 1
            chosen = next(iter(unplaced))
            place(chosen, point)
            print(f"Placed left adjacency {chosen} at {point}")
            return
        if up in map:
            up_cell = map[up]
            unplaced = edgelist[up_cell] - placed_points
            assert len(unplaced) == 1
            chosen = next(iter(unplaced))
            place(chosen, point)
            print(f"Placed up adjacency {chosen} at {point}")
            return

    for y in range(square_side_len):
        start = (0, y)
        len_diagonal = y + 1
        # pull the whole diagonal so we can sort it
        to_visit = [
            tuple2_add(start, tuple2_scalar_mul((1, -1), k))
            for k in range(len_diagonal)
        ]
        # sort the outer edges to the end
        for p in sorted(to_visit, key=lambda x: 1 if x[1] == 0 or x[0] == 0 else 0):
            visit(p)

    for x in range(1, square_side_len):
        start = (x, square_side_len - 1)
        len_diagonal = square_side_len - x
        to_visit = [
            tuple2_add(start, tuple2_scalar_mul((1, -1), k))
            for k in range(len_diagonal)
        ]
        for p in sorted(to_visit, key=lambda x: 1 if x[1] == 0 or x[0] == 0 else 0):
            visit(p)

    assert len(placed_points) == square_side_len * square_side_len
    assert len(unplaced_points) == 0

    reverse_lookup = {v: k for k, v in map.items()}
    M = get_transform(
        reverse_lookup["1"],
        reverse_lookup["2"],
        reverse_lookup["3"],
        # givens from the problem
        (47, 30),
        (29, 59),
        (56, 35),
    )

    assert translate_point(M, reverse_lookup["1"]) == (47, 30)
    assert translate_point(M, reverse_lookup["2"]) == (29, 59)
    assert translate_point(M, reverse_lookup["3"]) == (56, 35)

    return translate_point(M, reverse_lookup["2026"])


def get_transform(s1, s2, s3, d1, d2, d3) -> np.ndarray:

    src = np.array([[s1[0], s1[1], 1], [s2[0], s2[1], 1], [s3[0], s3[1], 1]])
    dst = np.array([[d1[0], d1[1]], [d2[0], d2[1]], [d3[0], d3[1]]])

    # Solve for the transformation parameters
    params = np.linalg.solve(src, dst)

    # Construct the 3x3 transformation matrix
    return np.vstack([params.T, [0, 0, 1]])


def translate_point(M, point) -> tuple[int, int]:
    vec = np.array([point[0], point[1], 1])
    transformed = M @ vec
    return tuple(np.rint(transformed[:2]).astype(int).tolist())


def main() -> None:
    with open("day06_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print("--")
        print(part_two(lines))


if __name__ == "__main__":
    main()
