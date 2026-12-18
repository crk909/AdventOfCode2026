"""Advent of Code 2026 - Day 3.

Puzzle: https://adventofcode.com/2026/day/3
"""
import pandas as pd

# Expected answers for testdata_3.txt (copy them from the puzzle text).
# Leave as None until you know them; `run.py 3 test` will check them.
TEST_EXPECTED_FIRST = None
TEST_EXPECTED_SECOND = None


def parse(inpt):
    """Turn the raw input text into something useful."""
    data_rows = inpt.strip().splitlines()
    rows = [[x for x in str] for str in data_rows]
    data = pd.DataFrame(rows)
    data_bools = data == "#"
    return data_bools

def check_square(grid, size, r, c):
    # print(size, r, c)
    if grid[r][c+size] and grid[r+size][c] and grid[r+size][c+size]:
        # print(size,r,c)
        return 1

    return 0

def check_rotated_squares_o(present, size, r, c):
    num_found = 0
    for i in range(size):
        # print("size:",size, " r:",r," c:",c, " i:",i)
        if (r+i, c+size-i) in present:
            # print(r,c,size,"found point 2:", "(", r+i, ", ",c+size-i, ")" )
            if (r+size-i, c-i) in present:
                print(r,c,size,"found point 3:", "(", r+size-i, ", ",c-i, ")" )
                if (r+size, c+size-(2*i)) in present:
                    print(r,c,size,"found point 4:", "(", r+size, ", ",c+size-(2*i), ")" )
                    num_found += 1                
        
        # Check point 3 and 4. 
        # (0,2) -> (0,2) -> (0,2)
        # (0,6) -> (1,5) -> (2,4)  (r+1, c+size-i)
        # (4,2) -> (3,1) -> (2,0)  (r+size-i, c-i)
        # (4,6) -> (4,4) -> (4,2)  (r, c+size -2i)
    
    
    return num_found    

def check_rotated_squares(present, size, r, c):
    num_found = 0
    for i in range(size):
        if (r+i, c+size-i) in present:
            if (r+size-i, c-i) in present:
                if (r+size, c+size-(2*i)) in present:
                    print(r,c,size,"found point 4:", "(", r+size, ", ",c+size-(2*i), ")" )
                    num_found += 1
    return num_found                


def solve_first(text):
    data = parse(text)
    grid_size = data.shape[0]
    # print(grid_size)
    # print(data)
    num_squares = 0
    for sq_size in range(1,grid_size):
        for row in range(grid_size-sq_size):
            for col in range(grid_size-sq_size):
                if data[row][col]:
                    num_squares += check_square(data, sq_size, row, col)
    return num_squares


def solve_second(text):
    data = parse(text)
    print(data)
    grid_size = data.shape[0]
    num_squares = 0
    # Faster plan: Convert to set of (r,c) pairs.
    # Then check against those instead of indexing
    yes_set = set()
    for row in range(grid_size):
        for col in range(grid_size):
            if data[col][row]:
                yes_set.add((row,col))
    print(yes_set)
    for sq_size in range(1,grid_size):
        for row in range(grid_size-sq_size):
            for col in range(grid_size):
                if (row,col) in yes_set:
                    num_squares += check_rotated_squares(yes_set, sq_size, row, col)
    return num_squares
        
