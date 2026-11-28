"""Command-line entry point: ``bongoh`` or ``python -m bongoh``."""

from __future__ import annotations

import argparse
from typing import Sequence

from . import __version__


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bongoh")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.parse_args(argv)
    print(f"bongoh {__version__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
