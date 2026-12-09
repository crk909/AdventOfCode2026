# Advent of Code

My [Advent of Code](https://adventofcode.com) solutions, in Python.

## Layout

```
run.py                         runner: test data, first star, second star
templates/solution_template.py starting point for each day
solutions/dayXX.py             one file per day
inputs/testdata_X.txt          example input from the puzzle text
inputs/dayX_first.txt          my puzzle input for star 1
inputs/dayX_second.txt         my puzzle input for star 2
```

## Daily workflow

```bash
python run.py 5 new      # make solutions/day05.py and the three empty input files
# paste the example into inputs/testdata_5.txt and set TEST_EXPECTED_FIRST in day05.py
# paste your puzzle input into inputs/day5_first.txt (and day5_second.txt)
python run.py 5 test     # both stars against the test data, PASS/FAIL against expected
python run.py 5 first    # star 1 against the real input
python run.py 5 second   # star 2 against the real input
python run.py 5          # all of the above; stops if the test data fails
```

Each solution defines `solve_first(text)` and `solve_second(text)`, which get the
raw file contents and return the answer.

## Inputs

The Advent of Code author asks that puzzle inputs not be shared publicly, so
`inputs/day*_first.txt` and `inputs/day*_second.txt` are in `.gitignore`.
Test data (the examples from the puzzle text) is committed.
