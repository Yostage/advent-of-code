import functools
import itertools
import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any


def parse_lines(lines: list[str]) -> Any:
    def split_line(line: str) -> list[str]:
        return re.findall(r"\[([^\]]+)\]", line)

    return [split_line(line) for line in lines]


def apply_operation(op: str, value: str) -> str:
    # [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
    # [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
    # [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
    # [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
    # [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
    # [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

    if op.startswith("*"):
        return str(int(value) * int(op[1:]))
    elif op.startswith("/"):
        return str(int(value) // int(op[1:]))
    # elif op.startswith("+"):
    #     return value + int(op[1:])
    # elif op.startswith("-"):
    #     return value - int(op[1:])
    elif "->" in op:
        l, r = op.split("->")
        return value.replace(l, r)
    elif op == "oct":
        return oct(int(value))[2:]
    elif op == "bksp":
        return str(int(value) // 10)
    elif op.isdigit():
        if value == "0":
            return op
        else:
            return value + op
    else:
        raise ValueError(f"Unknown operation: {op}")


def part_one(lines) -> int:
    lines = parse_lines(lines)
    total = "0"
    ops = lines[0]
    results = set()
    # for op in lines[0]:
    #     result = apply_operation(op, total)
    #     print(f"Applying operation: {op} to total: {total} -> result: {result}")
    #     total = result

    # for comp in itertools.permutations(ops, 3):
    for comp in itertools.product(ops, repeat=3):
        total = "0"
        for op in comp:
            # print(f"Applying operation: {op} to total: {total}")
            result = apply_operation(op, total)
            # print(f"Applying operation: {op} to total: {total} -> result: {result}")
            total = result

        # print(f"Permutation: {comp} -> Total: {total}")
        results.add(total)

    return sum(int(result) for result in results)


def part_two(lines) -> int:
    parse_lines(lines)
    total = 0
    return total


def main() -> None:
    with open("day05_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
