"""Command-line interface for the standings calculator."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from standings.calculator import calculate_standings
from standings.csv_io import read_matches, write_standings
from standings.exceptions import FixtureError, RulesetError, ValidationError
from standings.rulesets import get_ruleset, list_rulesets


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="standings",
        description="Calculate football league standings from CSV match results.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    calculate = subparsers.add_parser(
        "calculate",
        help="Calculate league standings from match results.",
        epilog=_format_ruleset_choices(),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    calculate.add_argument(
        "--input",
        "-i",
        type=str,
        help="Path to the input CSV file. If omitted, reads from stdin.",
    )
    calculate.add_argument(
        "--output",
        "-o",
        type=str,
        help="Path to the output CSV file. If omitted, writes to stdout.",
    )
    calculate.add_argument(
        "--ruleset",
        "-r",
        type=str,
        required=True,
        help="Ruleset to use for ranking (e.g., english-first-division-1974-75).",
    )

    return parser


def _format_ruleset_choices() -> str:
    choices = [f"  {r.name()} - {r.description()}" for r in list_rulesets()]
    return "\n".join(["Available rulesets:"] + choices)


def _read_input(input_path: str | None) -> str:
    if input_path is None:
        return sys.stdin.read()
    try:
        return Path(input_path).read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise FixtureError(f"Input file not found: {input_path}") from exc
    except OSError as exc:
        raise FixtureError(f"Could not read input file: {exc}") from exc


def _write_output(output_path: str | None, content: str) -> None:
    if output_path is None:
        sys.stdout.write(content)
        return
    try:
        Path(output_path).write_text(content, encoding="utf-8")
    except OSError as exc:
        raise FixtureError(f"Could not write output file: {exc}") from exc


def _run_calculate(args: argparse.Namespace) -> int:
    try:
        ruleset = get_ruleset(args.ruleset)
    except KeyError as exc:
        raise RulesetError(
            f"{exc}.\n\n{_format_ruleset_choices()}"
        ) from exc

    input_text = _read_input(args.input)
    matches = read_matches(input_text)
    standings = calculate_standings(matches, ruleset)
    output_text = write_standings(standings)
    _write_output(args.output, output_text)
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "calculate":
            return _run_calculate(args)
        return 1
    except ValidationError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except RulesetError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 3
    except FixtureError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
