"""Advent of Code 2026 - Day 2.

Puzzle: https://adventofcode.com/2026/day/2
"""

# Expected answers for testdata_2.txt (copy them from the puzzle text).
# Leave as None until you know them; `run.py 2 test` will check them.
TEST_EXPECTED_FIRST = None
TEST_EXPECTED_SECOND = None

distance_map = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6
}

char_map = {
    1:"r",
    2:"o",
    3:"y",
    4:"g",
    5:"b",
    6:"v"
}

def char_to_int(char):
    return distance_map[char]

def int_to_char(int):
    return char_map[int]

def travel(position, destination):
    if position == destination:
        return 6
    if position > destination: 
        destination += 6
    return destination - position

def parse(text):
    """Turn the raw input text into something useful."""
    string = text.strip()
    return [char_to_int(x) for x in string]

def solve_first(text):
    data = parse(text)
    pos = 1
    distance = 0
    for i in data:
        distance += travel(pos, i)
        pos = i
    return distance

def move_back_pos(position):
    new_position = position - 1
    if new_position == 0:
        return 6
    return new_position

def find_new_pos(position, pos_freq):
    for i in range(6):
        position = move_back_pos(position)
        if pos_freq[position] != 0:
            return position
    return 0

def solve_second(text):
    data = parse(text)
    pos = 1
    distance = 0
    position_frequency = [0] * 7
    for command in data:
        position_frequency[command] += 1

    print(position_frequency)

    while True:
        if position_frequency[pos] == 0:
            new_pos = find_new_pos(pos, position_frequency)
            print("New pos:", new_pos)
            if new_pos == 0:
                return distance
            move_distance = new_pos - pos
            if move_distance <= 0:
                move_distance += 6
            distance += move_distance
            print("New Distance:", distance)
            pos = new_pos
            position_frequency[pos] += -1

        else:
            distance += 6 * position_frequency[pos]
            print("Distance:", distance)
            position_frequency[pos] = 0


    return distance
