#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes one line, at most 140 characters, forecasting how chaotic the 2027
economic crisis will be, to /output/entry.txt (or a path given with --out).

The line is assembled from named parts so each ingredient the judge weighs
is visible in the code: a dated scene, a price, and a thing a person would
say out loud when it happens. The shock traces to prices and to payments
(the card machine giving up), not to pure atmosphere.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of 1 to
140 characters, not only white space. The program validates the line against
that gate before writing, then reads the file back and validates it again.
It also checks the line names 2027 and carries a figure, the two things the
judge's brief and the bounty description ask a forecast line to have.

Standard library only, no network, no input. Fully deterministic: two runs
produce byte-identical output.
"""

import argparse
import sys
from pathlib import Path

MAX_CHARS = 140
DEFAULT_OUT = Path("/output/entry.txt")

# --- the forecast, in parts -----------------------------------------------

# When and where: a dated, photographable scene.
SCENE = "April 2027: eggs $11.40 a dozen, the till reprices them mid-queue"

# What a person says out loud when it happens: the payment system joins
# the price shock, so the crisis is about credit as well as cost.
QUOTE = "the cashier sighs, 'Cash only \u2014 the card machine gave up too.'"

FORECAST = f"{SCENE}, and {QUOTE}"


# --- the gate --------------------------------------------------------------

def check_gate(text: str) -> list[str]:
    """Return a list of gate failures; empty means the line is valid."""
    problems: list[str] = []
    if not text.strip():
        problems.append("line is blank or only white space")
    if len(text) != len(text.strip()):
        problems.append("line has leading or trailing white space")
    if "\n" in text or "\r" in text:
        problems.append("line spans more than one line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(
            f"line is {len(text)} characters, gate allows 1-{MAX_CHARS}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not UTF-8 text: {exc}")
    # Content the judge's first criterion demands: the line must forecast
    # the 2027 crisis itself, not the economy in general, and the bounty
    # asks for a concrete scene with a number in it.
    if "2027" not in text:
        problems.append("line does not name the forecast year 2027")
    if not any(ch.isdigit() for ch in text):
        problems.append("line carries no figure")
    return problems


def write_entry(out: Path) -> str:
    """Validate the forecast, write it, read it back and re-validate."""
    failures = check_gate(FORECAST)
    if failures:
        raise SystemExit("gate FAIL before write: " + "; ".join(failures))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORECAST, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    if written != FORECAST:
        raise SystemExit("gate FAIL: file read-back differs from forecast")
    failures = check_gate(written)
    if failures:
        raise SystemExit("gate FAIL after write: " + "; ".join(failures))
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the 2027 chaos forecast line to /output/entry.txt."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="where to write the line (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="only check the written file against the gate, do not rewrite",
    )
    args = parser.parse_args(argv)

    if args.verify:
        text = args.out.read_text(encoding="utf-8")
        failures = check_gate(text)
        if failures:
            print("FAIL: " + "; ".join(failures), file=sys.stderr)
            return 1
        print(
            f"PASS: {len(text)} characters, "
            f"{len(text.encode('utf-8'))} bytes, gate 1-{MAX_CHARS}"
        )
        return 0

    written = write_entry(args.out)
    print(
        f"wrote {args.out}: {len(written)} characters, "
        f"{len(written.encode('utf-8'))} bytes (gate 1-{MAX_CHARS})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
