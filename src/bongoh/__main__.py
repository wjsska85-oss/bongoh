"""Command-line entry point: ``bongoh`` or ``python -m bongoh``.

Usage:
    bongoh                  print the version line
    bongoh hello NAME       print a greeting
    bongoh FILE [FILE ...]  print the line count of each file
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from . import __version__


def greet(name: str) -> str:
    """Return the greeting for ``name``."""
    return f"안녕하세요, {name}님!"


def count_lines(path: str | Path) -> int:
    """Count lines in a file; a last line without a trailing newline still counts."""
    data = Path(path).read_bytes()
    count = data.count(b"\n")
    if data and not data.endswith(b"\n"):
        count += 1
    return count


def _hello(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(prog="bongoh hello", description="인사말을 출력합니다.")
    parser.add_argument("name", help="인사할 이름")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


def _count(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(
        prog="bongoh",
        description="파일의 줄 수를 셉니다. `bongoh hello 이름`으로 인사말을 출력할 수도 있습니다.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("files", nargs="*", metavar="FILE", help="줄 수를 셀 파일")
    args = parser.parse_args(argv)

    if not args.files:
        print(f"bongoh {__version__}")
        return 0

    status = 0
    for name in args.files:
        try:
            print(f"{count_lines(name)} {name}")
        except OSError as exc:
            print(f"bongoh: {name}: {exc.strerror or exc}", file=sys.stderr)
            status = 1
    return status


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "hello":
        return _hello(args[1:])
    return _count(args)


if __name__ == "__main__":
    raise SystemExit(main())
