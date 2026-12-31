"""Command-line entry point for Hellbench."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hellbench",
        description="Create and manage Minecraft Java mod projects.",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1.0.dev0")
    parser.add_subparsers(dest="command")
    return parser


def main() -> int:
    parser = build_parser()
    parser.parse_args()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
