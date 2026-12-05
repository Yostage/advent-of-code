import functools
import itertools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any



def parse_lines(lines: list[str]) -> Any:
    return [c for c in lines[0]]

trackloop ="roygbv"

@cache
def distance_between(cur: str, dest:str) -> int:
    cur_index = trackloop.index(cur)
    dest_index = trackloop.index(dest)
    if cur_index < dest_index:
        return dest_index - cur_index
    else:
        return len(trackloop) - cur_index + dest_index


def part_one(lines) -> int:
    lines = parse_lines(lines)
    
    track_iterator = itertools.cycle([c for c in trackloop])
    distance = 0
    
    pos = next(track_iterator)
    
    for dest in lines:
        # print(pos, dest, distance)
        distance += distance_between(pos, dest)
        pos = dest
        
    return distance



def part_two(lines) -> int:

    lines = parse_lines(lines)
    distance_map = {src: {dest: distance_between(src, dest) for dest in trackloop} for src in trackloop}
    # print(distance_map)
    cur = 'r'
    distance = 0
    # n.b. this should be a hash table
    remaining = list(lines)
    while len(remaining) > 0:
        dest = max(remaining, key=lambda dest: distance_map[cur][dest])
        distance += distance_map[cur][dest]
        # print(cur, dest, distance)
        cur = dest
        remaining.remove(dest)
    
    return distance


def main() -> None:
    with open("day02_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()

