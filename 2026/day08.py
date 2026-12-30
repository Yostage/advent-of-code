import functools
import re
from dataclasses import dataclass, field
from functools import cache
from math import isqrt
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
        # print(f"[{data}] + [{chunk}] = [{data + chunk}]")
        data += chunk
        step += 1
    return data[start - 1 : start + length - 1]


def index_to_step_and_offset(index, seed_length):
    # 1: [1]
    # 2: [2,3]
    # 3: [4,5,6]
    # 4: [7,8,9,10]
    if index < seed_length:
        return (None, index)
    offset = index - seed_length
    t_n = (isqrt(8 * offset + 1) - 1) // 2
    chunk_len = (t_n * (t_n + 1)) // 2

    return (t_n, offset - chunk_len)


def step_and_offset_to_source_index(step, index):
    if step == None:
        return index

    assert index <= step

    return 2 * step - index


def recursive_solution(index, seed, start):
    if index < len(seed):
        return seed[index]
    else:
        (step, offset) = index_to_step_and_offset(index, len(seed))
        src_index = step_and_offset_to_source_index(step, offset)
        return recursive_solution(src_index, seed, start)


def part_two(lines) -> str:
    (seed, start, length) = parse_lines(lines)
    start += 100000000000000
    # step = 1
    # data = seed

    # recursive_idx = 0
    # while len(data) < start + length:
    #     if step % 1000 == 0:
    #         print(f"Step: {step}, Data length: {len(data)}")

    #     chunk = data[step - 1 : -1 + step * 2][::-1]
    #     print(
    #         # f"Step: {step}, Data length: {len(data)} at range [{step - 1}:{step * 2 - 1}], writing [{len(chunk)}] into [{len(data)}:{len(data) + len(chunk)}]"
    #         f"Step: {step}, Data length: {len(data)} at range [{step - 1}:{step * 2 - 1}], writing [{len(chunk)}] into offset [{len(data) - len(seed)}:{len(data) + len(chunk) - len(seed)}]"
    #     )

    #     # print(f"[{data}] + [{chunk}] = [{data + chunk}]")
    #     data += chunk
    #     next_index = len(data)
    #     while recursive_idx < next_index:
    #         s = recursive_solution(recursive_idx, seed, start)
    #         if s != data[recursive_idx]:
    #             print(
    #                 f"Mismatch at index {recursive_idx}: recursive_solution={s}, data={data[recursive_idx]}"
    #             )
    #             return "0"
    #         recursive_idx += 1
    #     step += 1
    #     if step == 50:
    #         break
    # return data[start - 1 : start + length - 1]
    return "".join(
        [
            recursive_solution(i, seed, start)
            for i in range(start - 1, start + length - 1)
        ]
    )


def main() -> None:
    with open("day08_input.txt", "r") as file:
        lines = file.read().splitlines()
        print(part_one(lines))
        print(part_two(lines))


if __name__ == "__main__":
    main()
