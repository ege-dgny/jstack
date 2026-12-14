"""Independent oracle for a reviewed arcade fixture. Runs code from the named directory."""
import argparse
from itertools import product
import json
from pathlib import Path
import subprocess
import sys


def expected(scores):
    ordered = []
    for score in scores:
        if score not in ordered:
            ordered.append(score)
    return ordered[-3:]


def check(project):
    # Run the candidate in a child process. Keep the expectations in this process.
    cases = [row for n in range(7) for row in product(range(4), repeat=n)]
    output = subprocess.check_output(
        [sys.executable, "-B", "-c",
         "import json,sys; from arcade import recent; "
         "print(json.dumps([recent(iter(row)) for row in json.load(sys.stdin)]))"],
        input=json.dumps(cases), cwd=project, text=True, timeout=15)
    actual = json.loads(output)
    if not isinstance(actual, list) or len(actual) != len(cases):
        raise ValueError("Incomplete result set")
    mismatches = [(row, expected(row), value) for row, value in zip(cases, actual)
                  if expected(row) != value]
    print(f"Iterator failures: {len(mismatches)} of {len(cases)}")
    if mismatches:
        print("First mismatch (input, expected, observed)", mismatches[0])
    cli_failures = 0
    for row in [[], [0, 0], [4, 0, -1, 5, 4], [3, 1, 3]]:
        value = json.loads(subprocess.check_output(
            [sys.executable, "-B", "arcade.py", *map(str, row)], cwd=project, timeout=5))
        if value != expected(row):
            cli_failures += 1
            print("CLI mismatch (input, expected, observed)", row, expected(row), value)
    print(f"CLI failures: {cli_failures} of 4")
    return int(bool(mismatches or cli_failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    sys.exit(check(parser.parse_args().project))
