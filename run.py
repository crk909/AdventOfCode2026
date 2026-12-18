#!/usr/bin/env python3
"""Run an Advent of Code solution.

Usage:
    python run.py <day> new       create solution + empty input files from the template
    python run.py <day> test      run both stars against inputs/testdata_<day>.txt
    python run.py <day> first     run star 1 against inputs/input_<day>.txt
    python run.py <day> second    run star 2 against inputs/input_<day>.txt
    python run.py <day> sectest   run star 2 against inputs/testdata_<day>.txt
    python run.py <day> all       test, then first, then second (the default)
"""

import argparse
import datetime
import importlib.util
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOLUTIONS = ROOT / "solutions"
INPUTS = ROOT / "inputs"
TEMPLATE = ROOT / "templates" / "solution_template.py"
YEAR = datetime.date.today().year


def solution_path(day):
    return SOLUTIONS / f"day{day:02d}.py"


def input_path(day, mode):
    """Test data for "test"; both stars share the one puzzle input."""
    if mode == "test" or mode == "sectest":
        return INPUTS / f"testdata_{day}.txt"
    return INPUTS / f"input_{day}.txt"


def create_day(day):
    sol = solution_path(day)
    if sol.exists():
        print(f"{sol.relative_to(ROOT)} already exists, leaving it alone")
    else:
        sol.write_text(TEMPLATE.read_text().format(day=day, year=YEAR))
        print(f"created {sol.relative_to(ROOT)}")
    for mode in ("test", "first"):
        path = input_path(day, mode)
        if not path.exists():
            path.touch()
            print(f"created {path.relative_to(ROOT)}")


def load_solution(day):
    path = solution_path(day)
    if not path.exists():
        sys.exit(f"No solution for day {day}. Run: python run.py {day} new")
    spec = importlib.util.spec_from_file_location(f"day{day:02d}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_input(day, mode):
    path = input_path(day, mode)
    if not path.exists() or not path.read_text().strip():
        print(f"  [skip] {path.relative_to(ROOT)} is missing or empty")
        return None
    return path.read_text()


def timed(func, text):
    start = time.perf_counter()
    answer = func(text)
    return answer, (time.perf_counter() - start) * 1000


def run_test(module, day, stars=("first", "second")):
    print(f"Day {day} - test data")
    text = read_input(day, "test")
    if text is None:
        return True
    ok = True
    for star in stars:
        answer, ms = timed(getattr(module, f"solve_{star}"), text)
        expected = getattr(module, f"TEST_EXPECTED_{star.upper()}", None)
        if expected is None:
            status = "(no expected value set)"
        elif str(answer) == str(expected):
            status = "PASS"
        else:
            status = f"FAIL (expected {expected})"
            ok = False
        print(f"  {star:<6}: {answer}  {status}  [{ms:.1f} ms]")
    return ok


def run_star(module, day, star):
    print(f"Day {day} - {star} star")
    text = read_input(day, star)
    if text is None:
        return
    answer, ms = timed(getattr(module, f"solve_{star}"), text)
    print(f"  answer: {answer}  [{ms:.1f} ms]")


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="day")
    parser.add_argument("mode", nargs="?", default="all",
                        choices=["new", "test", "sectest", "first", "second", "all"])
    args = parser.parse_args()

    if args.mode == "new":
        create_day(args.day)
        return

    module = load_solution(args.day)
    if args.mode == "test":
        sys.exit(0 if run_test(module, args.day) else 1)
    if args.mode == "sectest":
        sys.exit(0 if run_test(module, args.day, stars=("second",)) else 1)
    if args.mode in ("first", "second"):
        run_star(module, args.day, args.mode)
        return

    # all: stop before the real inputs if the test data fails
    if not run_test(module, args.day):
        sys.exit("Test data failed - fix that before running the real inputs.")
    run_star(module, args.day, "first")
    run_star(module, args.day, "second")


if __name__ == "__main__":
    main()
