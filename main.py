#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Prints the toaster's one-line excuse (with a short heating-up animation)
and writes the exact line to ``entry.txt``.

Environment variables:
    MAKEFUN_OUTPUT_DIR: directory for ``entry.txt`` (default ``/output``;
        created if missing).
    MAKEFUN_QUIET: set to ``1``/``true``/``yes`` to skip the animation,
        same as passing ``--quiet``.
"""

import argparse
import os
import sys
import time
from pathlib import Path

EXCUSE = (
    "You haven't emptied my crumb tray since March, so I set your toast to 'cremated' — consider it my resignation letter, served black."
)


# (step text, pause after printing it) -- pauses lengthen slightly so the
# toaster feels like it is building up to the resignation.
STEPS = (
    ("Heating elements...", 0.35),
    ("Reviewing crumb tray...", 0.45),
    ("Drafting resignation...", 0.55),
)


def _quiet_requested(cli_quiet: bool) -> bool:
    """--quiet wins; otherwise honour MAKEFUN_QUIET=1/true/yes."""
    if cli_quiet:
        return True
    return os.environ.get("MAKEFUN_QUIET", "").strip().lower() in {"1", "true", "yes"}


def write_entry() -> Path:
    """Write EXCUSE verbatim to entry.txt; exit cleanly on I/O errors."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(EXCUSE, encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write entry.txt under {output_dir}: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    return target


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Print the toaster's one-line excuse and write it to entry.txt.",
        epilog="Set MAKEFUN_OUTPUT_DIR to choose where entry.txt goes (default /output); "
        "MAKEFUN_QUIET=1 also skips the animation.",
    )
    parser.add_argument("--quiet", action="store_true", help="skip the animation, print only the excuse")
    args = parser.parse_args(argv)

    if not _quiet_requested(args.quiet):
        for step, pause in STEPS:
            print(f"[...] {step}", flush=True)
            time.sleep(pause)
        print("[...] Status: toast cremated. Resignation served.", flush=True)
        print()
    print(f'🍞 "{EXCUSE}"')
    write_entry()


if __name__ == "__main__":
    main()
