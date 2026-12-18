"""Advent of Code 2026 - Day 4.

Puzzle: https://adventofcode.com/2026/day/4
"""

import numpy as np

# Expected answers for testdata_4.txt (copy them from the puzzle text).
# Leave as None until you know them; `run.py 4 test` will check them.
TEST_EXPECTED_FIRST = None
TEST_EXPECTED_SECOND = None

char_set = {"r":1,
            "o":2,
            "y":3,
            "g":4,
            "b":5,
            "v":6,
            "?":0}

def parse(text):
    """Turn the raw input text into something useful."""
    raw = text.strip().splitlines()
    translated = []
    for row in raw:
        translated.append([char_set[c] for c in row])
    return translated

def check_all_unique(sets):
    for set in sets:
        # print(set)
        if len(set) > 1:
            return False
    return True

def min_sequence(sequence):
    # print(sequence)
    for i in range(1,len(sequence)):
        sets = [set() for x in range(i)]
        for j in range(len(sequence)):
            if sequence[j] != 0:
                sets[j%i].add(sequence[j])
        # print(i, sets)
        if check_all_unique(sets):
            return i
    return len(sequence)

def solve_first(text):
    data = parse(text)
    num_instructions = 0
    for i in data:
        next_inst = min_sequence(i)
        print(next_inst)
        num_instructions += next_inst

    return num_instructions


def solve_second(text):
    data = parse(text)
    combined = []
    for i in data:
        combined.extend(i)
    return min_sequence(combined)
