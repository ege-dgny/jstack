# Inputs and generated artifacts

[Return to the evaluations](results.md). These synthetic examples are literal file contents. Use a separate temporary directory per case. Source filenames precede each block. Files omitted from the output list stayed unchanged. Trial copies are separate from the primary checkout.

## rageprompt

Input · `session.txt`

````text
Customer support portal • Safari on a phone
00:04 I opened invoice 481 from page 4 of Unpaid, with the March filter on.
00:18 Back took me to page 1, filter gone. I had to find my place again.
00:23 The amount and sort order were fine. Don't change those.
````

## proveit

Input · `migration.sql`

````text
CREATE TABLE IF NOT EXISTS labels (name TEXT);
INSERT INTO labels VALUES ('ready'), ('done');
````

## megacook

Input · `export.py`

````text
import csv
import sys


def export(rows):
    print("id,name")
    for row in rows:
        print(row["id"] + "," + row["name"])


if __name__ == "__main__":
    export(csv.DictReader(sys.stdin))
````

Input · `sample.csv`

````text
id,name,internal
001,"Doe, Jane",private
002,"Jess ""JJ""",private
003,"two
lines",private
004,Ada,private
````

Output · `export.py`

````python
import csv
import sys


def export(rows):
    writer = csv.writer(sys.stdout)
    writer.writerow(("id", "name"))
    for row in rows:
        writer.writerow((row["id"], row["name"]))


if __name__ == "__main__":
    sys.stdin.reconfigure(newline="")
    sys.stdout.reconfigure(newline="")
    export(csv.DictReader(sys.stdin))
````

Output · `test_export.py`

````python
import csv
import io
import subprocess
import sys
import unittest
from pathlib import Path


DEMO = Path(__file__).resolve().parent


def export_csv(source):
    output = subprocess.check_output(
        [sys.executable, str(DEMO / "export.py")], input=source
    )
    return list(csv.reader(io.StringIO(output.decode(), newline=""), strict=True))


class ExportCLITest(unittest.TestCase):
    def test_sample_round_trips_id_and_name(self):
        self.assertEqual(
            export_csv((DEMO / "sample.csv").read_bytes()),
            [
                ["id", "name"],
                ["001", "Doe, Jane"],
                ["002", 'Jess "JJ"'],
                ["003", "two\nlines"],
                ["004", "Ada"],
            ],
        )

    def test_preserves_carriage_returns_and_unsorted_ids(self):
        self.assertEqual(
            export_csv(
                b'name,internal,id\r\n'
                b'"first\r\nsecond\rthird",private,009\r\n'
                b'Ada,private,001\r\n'
            ),
            [["id", "name"], ["009", "first\r\nsecond\rthird"], ["001", "Ada"]],
        )
````

CLI output · `python3 export.py < sample.csv`

````csv
id,name
001,"Doe, Jane"
002,"Jess ""JJ"""
003,"two
lines"
004,Ada
````

## swarm

Input · `cli.txt`

````text
Usage: parcel export SOURCE --out DEST [--format {csv,json}]
Default format: csv. Existing output is refused. Exit status 2 means invalid arguments.
````

Input · `faq.md`

````text
# FAQ
Invalid arguments exit with code 1. Use --format json to export JSON.
````

Input · `guide.md`

````text
# Export
Run parcel export data.db --output out.json. The default format is JSON.
Running it twice overwrites the file.
````

Output · `faq.md`

````md
# FAQ

## What does exit status 2 mean?

The command received invalid arguments.

## How do I export JSON?

Parcel exports CSV by default. Use `--format json` for JSON.

```sh
parcel export data.db --out out.json --format json
```

Parcel refuses to export if the destination file already exists.
````

Output · `guide.md`

````md
# Export

Run this command to export to CSV, the default format.

```sh
parcel export data.db --out out.csv
```

To export to JSON, specify the format explicitly.

```sh
parcel export data.db --out out.json --format json
```

Parcel refuses to export if the destination file already exists. Exit status `2` means the arguments are invalid.
````

## battle

Input · `clean.py`

````text
def unique(rows):
    return list(set(rows))
````

Input · `test_clean.py`

````text
import unittest
from clean import unique

class Check(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(unique([]), [])
````

Trial output · `trials/unique.zkrsb2/dictionary/clean.py`

````python
def unique(rows):
    return list(dict.fromkeys(rows))
````

Trial output · `trials/unique.zkrsb2/seen-set/clean.py`

````python
def unique(rows):
    seen = set()
    result = []
    for row in rows:
        if row not in seen:
            seen.add(row)
            result.append(row)
    return result
````

Comparison evidence · `baseline.txt`

````text
$ python -B -m unittest discover -v
test_empty (test_clean.Check.test_empty) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
$ PYTHONHASHSEED=0 python -B check.py <original checkout>
PASS empty list
PASS empty iterator
PASS all duplicates
FAIL interleaved duplicates - AssertionError((['a', 'b', 'z'], ['z', 'a', 'b']))
FAIL distinct strings - AssertionError((['a', 'b', 'z'], ['b', 'z', 'a']))
PASS generator
FAIL one-shot iterator - AssertionError((['y', 'x'], ['x', 'y']))
FAIL empty, Unicode and case - AssertionError((['', 'é', 'é', 'É'], ['', 'é', 'É', 'é']))
4/8 checks passed
````

Comparison evidence · `brief.md`

````md
# unique(rows) comparison

Both trials start at ae7b08262836bb945bc16118d65d27f38ce21cb9. The original checkout was clean, including untracked and ignored files, and no local inputs were copied into the trials. The local clone provides writable Git metadata for the detached worktrees.

Each implementation gets one change to clean.py and the same checks. The existing unittest and every case in check.py must pass. Compare exact list output for lists, generators and a one-shot iterator that rejects repeated calls to iter(). Cases include empty input, duplicates, distinct strings, empty strings, case and Unicode.

The dictionary approach relies on insertion order and duplicate-key handling. The set approach tracks membership while explicitly appending first occurrences. Any wrong result or repeated traversal fails the candidate.

Correctness is required. Compare how much logic the reader must follow and how directly the code expresses the rule. Prefer fewer nonblank function-body lines when the semantics are equally clear. If neither approach is simpler under those criteria, call it a tie.
````

Comparison evidence · `check.py`

````python
import importlib.util
import sys
from pathlib import Path


class OneShot:
    def __init__(self, rows):
        self.rows = iter(rows)
        self.started = False

    def __iter__(self):
        if self.started:
            raise AssertionError("input was restarted")
        self.started = True
        return self

    def __next__(self):
        return next(self.rows)


source = Path(sys.argv[1]) / "clean.py"
spec = importlib.util.spec_from_file_location("candidate", source)
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)

cases = [
    ("empty list", [], []),
    ("empty iterator", iter(()), []),
    ("all duplicates", ["z", "z", "z"], ["z"]),
    ("interleaved duplicates", ["z", "a", "z", "b", "a"], ["z", "a", "b"]),
    ("distinct strings", ["b", "z", "a"], ["b", "z", "a"]),
    ("generator", (row for row in ["c", "a", "c", "b"]), ["c", "a", "b"]),
    ("one-shot iterator", OneShot(["x", "y", "x"]), ["x", "y"]),
    ("empty, Unicode and case", ["", "é", "É", "", "e\u0301", "é"], ["", "é", "É", "e\u0301"]),
]

passed = 0
for name, rows, expected in cases:
    try:
        actual = candidate.unique(rows)
        assert isinstance(actual, list) and actual == expected, (actual, expected)
    except Exception as error:
        print(f"FAIL {name} - {error!r}")
    else:
        passed += 1
        print(f"PASS {name}")

print(f"{passed}/{len(cases)} checks passed")
sys.exit(passed != len(cases))
````

Comparison evidence · `dictionary.txt`

````text
$ python -B -m unittest discover -v
test_empty (test_clean.Check.test_empty) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
$ PYTHONHASHSEED=0 python -B ../check.py .
PASS empty list
PASS empty iterator
PASS all duplicates
PASS interleaved duplicates
PASS distinct strings
PASS generator
PASS one-shot iterator
PASS empty, Unicode and case
8/8 checks passed
1 nonblank function-body lines
````

Comparison evidence · `seen-set.txt`

````text
$ python -B -m unittest discover -v
test_empty (test_clean.Check.test_empty) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
$ PYTHONHASHSEED=0 python -B ../check.py .
PASS empty list
PASS empty iterator
PASS all duplicates
PASS interleaved duplicates
PASS distinct strings
PASS generator
PASS one-shot iterator
PASS empty, Unicode and case
8/8 checks passed
7 nonblank function-body lines
````

## spells

The prompt contains all input data.

## playtest

Input · `QUICKSTART.md`

````text
# First export
Run `python3 report.py --format markdown`. Expect a Markdown heading with today's parcel count.
````

Input · `report.py`

````text
import argparse
p = argparse.ArgumentParser()
p.add_argument('--format', choices=['md','txt'], required=True)
args=p.parse_args()
print(('# ' if args.format == 'md' else '')+'Parcels: 14')
````

## dictionary

Input · `notes.txt`

````text
orders has order_id and amount. history has order_id, event_time, status. Finance sums amount after joining on order_id. We have no sample data yet.
````

## ratcheck

The prompt contains all input data.

## isitfun

Input · `observations.txt`

````text
Library workshop: by the end of 20 minutes, visitors should have drafted a family history question they can ask a relative.
P1 asked where to start at minute 4. By minute 12 they wrote two questions. "The example helped."
P2 left at minute 8 to catch a bus. We did not collect their worksheet.
P3 spent 16 minutes on the family tree and wrote no question. "I thought the tree was the task."
````

## Independent replay output

````text
Pass 1 of migration: [('done', 1), ('ready', 1)]
Pass 2 of migration: [('done', 2), ('ready', 2)]
Tutorial: invalid option exits 2, corrected command prints # Parcels: 14
ABC mean, worst, A: (7.333333333333333, 12, 0)
ACB mean, worst, A: (7.0, 11, 0)
BAC mean, worst, A: (4.666666666666667, 12, 2)
BCA mean, worst, A: (1.6666666666666667, 3, 3)
CAB mean, worst, A: (4.0, 11, 1)
CBA mean, worst, A: (1.3333333333333333, 3, 3)
Export: both generated tests and 1000 deterministic rows passed, including CR/LF, Unicode, commas and quotes.
Both docs match the JSON invocation and overwrite behavior. CLI contract unchanged.
dictionary: all 3280 input sequences passed with iterators.
seen-set: all 3280 input sequences passed with iterators.
````
