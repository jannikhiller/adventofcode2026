#!/usr/bin/env python

import argparse
import datetime
import functools
import os
import subprocess
from pathlib import Path
from subprocess import PIPE

YEAR = 2026
DAYS = 12
TZ = datetime.timezone(datetime.timedelta(hours=-5))
PROJECT_ROOT = Path(__file__).parent


@functools.cache
def get_session():
    import requests

    session = requests.Session()
    cookie = os.getenv("AOC_SESSION")
    if cookie is None:
        raise RuntimeError("No session cookie in the environment.")
    requests.utils.add_dict_to_cookiejar(session.cookies, {"session": cookie})
    return session


def get_input(day: int) -> str:
    path = PROJECT_ROOT / f"inputs/input_{day:02}"
    if not path.is_file():
        input = (
            get_session().get(f"https://adventofcode.com/{YEAR}/day/{day}/input").text
        )
        with open(path, "w") as file:
            file.write(input)
    with open(path, "r") as file:
        return file.read()


def submit(day: int, part: int, submission: int) -> str:
    from bs4 import BeautifulSoup

    assert part in (1, 2)
    result = get_session().post(
        f"https://adventofcode.com/{YEAR}/day/{day}/answer",
        data={"level": part, "answer": submission},
    )
    soup = BeautifulSoup(result.text, "html.parser")
    message = soup.select_one("body > main > article > p")
    if message is None:
        raise ValueError("AoC response is missing the submission message")
    return message.get_text().strip()


def get_tests(day: int) -> list[tuple[str, str, str, str]]:
    tests = []
    for path in (PROJECT_ROOT / "days").glob(f"day{day:02}.test*"):
        with open(path, "r") as file:
            content = file.read().strip()
            inp, part1, part2 = content.rsplit("\n", 2)
            tests.append((path.name, inp, part1, part2))
    return tests


def run(day: int, inp: str) -> tuple[str, str]:
    script = PROJECT_ROOT / f"days/day{day:02}.py"
    process = subprocess.Popen(["python", script], stdout=PIPE, stdin=PIPE, text=True)
    out, err = process.communicate(inp)
    if err:
        print(f"ERROR:\n{err}")
    lines = out.splitlines()
    if len(lines) < 2:
        lines += [""] * (2 - len(lines))
    *additional, part1, part2 = lines
    if additional:
        print("additional output:\n" + "\n".join(additional))
    return (part1, part2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--day", type=int)
    parser.add_argument("-n", "--no-tests", action="store_true")
    parser.add_argument("-t", "--test-only", action="store_true")
    parser.add_argument("-s", "--submit", type=int, choices=(1, 2))
    args = parser.parse_args()

    if not args.day:
        day_date = min(
            datetime.datetime(YEAR, 12, DAYS, tzinfo=TZ), datetime.datetime.now(tz=TZ)
        )
        args.day = (day_date - datetime.datetime(YEAR, 12, 1, tzinfo=TZ)).days + 1

    if not args.no_tests:
        for name, inp, part1, part2 in get_tests(args.day):
            s = f"running test {name}:"
            print(f"{s}\n" + "=" * len(s))
            result1, result2 = run(args.day, inp)
            for expected, got in [(part1, result1), (part2, result2)]:
                if expected == got:
                    print("PASS")
                else:
                    print(f"FAIL: {expected=} {got=}")
            print()

    if not args.test_only:
        print("running on live input")
        print("=====================")
        result1, result2 = run(args.day, get_input(args.day))
        print(result1)
        print(result2)
        print()

        if args.submit is not None:
            part = args.submit
            print(f"submitting part {part}")
            print("=================")
            print(submit(args.day, part, [result1, result2][part - 1]))


if __name__ == "__main__":
    main()
