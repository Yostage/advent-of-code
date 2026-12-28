import functools
import re
from collections import defaultdict
from dataclasses import dataclass, field
from functools import cache
from typing import Any

import numpy as np

from util import Point2D, tuple2_add, tuple2_scalar_div, tuple2_scalar_mul, tuple2_sub


@dataclass
class Location:
    name: str
    src: str
    location: Point2D | None = None
    between: tuple[str, str] | None = None
    offset: Point2D | None = None
    relative_to: str | None = None
    all_named: set[str] = field(default_factory=set)


def parse_lines(lines: list[str]) -> list[Location]:
    def parse_line(line: str) -> Location:
        if "is at" in line:
            match = re.match(r"(\w+) is at (\d+),(\d+)", line)
            if match:
                name, x, y = match.groups()
                return Location(
                    src=line, name=name, location=(int(x), int(y)), all_named={name}
                )
        elif "from" in line:
            match = re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line)
            if match:
                name, dx, dy, relative_to = match.groups()
                return Location(
                    src=line,
                    name=name,
                    offset=(int(dx), int(dy)),
                    relative_to=relative_to,
                    all_named={name, relative_to},
                )
        elif "is between" in line:
            match = re.match(r"(\w+) is between (\w+) and (\w+)", line)
            if match:
                name, a, b = match.groups()
                return Location(
                    src=line, name=name, between=(a, b), all_named={name, a, b}
                )
        else:
            raise ValueError(f"Unrecognized line format: {line}")

    # A is at 10606,13707
    # B is +17,-161 from A
    # SHOVEL is between F and C
    return [parse_line(line) for line in lines]


def part_one(lines) -> tuple[int, int]:
    def visit(l: Location):
        if l.location is not None:
            return l.location
        if l.between:
            a, b = l.between
            loc_a = visit(locations_by_name[a])
            loc_b = visit(locations_by_name[b])
            l.location = ((loc_a[0] + loc_b[0]) // 2, (loc_a[1] + loc_b[1]) // 2)
            return l.location
        if l.relative_to:
            rel_loc = visit(locations_by_name[l.relative_to])
            assert l.offset is not None
            l.location = tuple2_add(rel_loc, l.offset)
            return l.location
        raise ValueError(f"Cannot determine location for {l.name}")

    locations = parse_lines(lines)
    locations_by_name = {loc.name: loc for loc in locations}
    return visit(locations_by_name["SHOVEL"])


def part_two(lines) -> tuple[int, int]:

    locations = parse_lines(lines)

    var_to_idx = {}
    M_rows = []
    b_rows = []

    def ensure_var(name):
        if name not in var_to_idx:
            var_to_idx[name] = len(var_to_idx)
            for row in M_rows:
                row.append(0.0)

    def add_equation(terms, rhs):
        """
        terms: dict mapping variable name -> coefficient, e.g. {"A": 1, "B": -2, "C": 1}
        rhs: sequence of coordinates, e.g. (0, 0) or [0, 0, 0]
        """
        for name in terms:
            ensure_var(name)

        row = [0.0] * len(var_to_idx)
        for name, coeff in terms.items():
            row[var_to_idx[name]] += coeff

        M_rows.append(row)
        b_rows.append(list(rhs))

    for loc in locations:
        if loc.location is not None:
            add_equation({loc.name: 1}, loc.location)
        elif loc.between:
            a, c = loc.between
            b = loc.name
            add_equation({a: 1, c: 1, b: -2}, (0, 0))
        elif loc.relative_to:
            rel = loc.relative_to
            add_equation({rel: -1, loc.name: 1}, loc.offset)
        else:
            raise ValueError(f"Cannot determine location for {loc.name}")

    M = np.array(M_rows, dtype=float)
    b = np.array(b_rows, dtype=float)

    solution, _, _, _ = np.linalg.lstsq(M, b, rcond=None)
    rounded = np.rint(solution).astype(int)

    results_by_name = {name: rounded[idx] for name, idx in var_to_idx.items()}
    print("X =", results_by_name["X"])
    # return tuple(rounded[idx].tolist())
    return tuple(results_by_name["X"].tolist())


def main() -> None:
    with open("day07_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
