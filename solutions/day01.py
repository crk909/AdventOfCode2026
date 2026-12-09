"""Advent of Code 2026 - Day 1.

Puzzle: https://adventofcode.com/2026/day/1
"""

# Expected answers for testdata_1.txt (copy them from the puzzle text).
# Leave as None until you know them; `run.py 1 test` will check them.
TEST_EXPECTED_FIRST = None
TEST_EXPECTED_SECOND = None


def parse(text):
    """Turn the raw input text into something useful."""
    text =  text.strip().splitlines()
    # print(text)
    return text
    
def find_most_frequent(freq_dict):
    freq_set = [(k,v) for k,v in freq_dict.items()]
    freq_set.sort(key=lambda x: x[1], reverse=True)
    high_vals = []
    for i in range(3):
        high_vals.append(freq_set[i][0])
    return high_vals

def find_least_frequent(freq_dict):
    freq_set = [(k,v) for k,v in freq_dict.items()]
    freq_set.sort(key=lambda x: x[1])
    low_vals = []
    for i in range(3):
        low_vals.append(freq_set[i][0])
    return low_vals

def product(list):
    i = 1
    for num in list:
        i *= int(num)
    return i


def solve_first(text):
    data = parse(text)
    freq_dict = {}
    for num in data:
        if num not in freq_dict.keys():
            freq_dict[num] = 1
        else:
            freq_dict[num] += 1

    vals = find_most_frequent(freq_dict)
    return product(vals)


def solve_second(text):
    data = parse(text)
    freq_dict = {}
    for num in data:
        if num not in freq_dict.keys():
            freq_dict[num] = 1
        else:
            freq_dict[num] += 1

    vals = find_least_frequent(freq_dict)
    return product(vals)
