"""CSV input/output adapters for the standings calculator."""

from __future__ import annotations

import csv
import io
import math
from typing import Any

from standings.exceptions import ValidationError
from standings.models import MatchResult, Standing


REQUIRED_COLUMNS = ["date", "home_team", "away_team", "home_goals", "away_goals"]

OUTPUT_COLUMNS = [
    "position",
    "team",
    "played",
    "won",
    "drawn",
    "lost",
    "goals_for",
    "goals_against",
    "goal_average",
    "goal_difference",
    "points",
]


def read_matches(source: str) -> list[MatchResult]:
    """Parse CSV text into a list of MatchResult objects.

    Args:
        source: CSV text containing match results.

    Returns:
        A list of validated MatchResult objects.

    Raises:
        ValidationError: If the CSV header is missing required columns or a row
            fails validation.
    """
    reader = csv.DictReader(io.StringIO(source, newline=""))
    if reader.fieldnames is None:
        raise ValidationError("CSV input is empty or has no header row")

    fieldnames = [name.strip() for name in reader.fieldnames]
    missing = [col for col in REQUIRED_COLUMNS if col not in fieldnames]
    if missing:
        raise ValidationError(f"Missing required columns: {', '.join(missing)}")

    results: list[MatchResult] = []
    for row_number, row in enumerate(reader, start=2):
        results.append(_parse_row(row, row_number, fieldnames))
    return results


def _parse_row(
    row: dict[str, str | None],
    row_number: int,
    fieldnames: list[str],
) -> MatchResult:
    """Parse and validate a single CSV row into a MatchResult."""
    values: dict[str, str] = {}
    for col in REQUIRED_COLUMNS:
        raw = row.get(col)
        if raw is None:
            raise ValidationError(f"Row {row_number}: missing value for '{col}'")
        values[col] = raw.strip()
        if not values[col] and col.endswith("_team"):
            raise ValidationError(
                f"Row {row_number}: '{col}' must be a non-empty string"
            )
        if not values[col] and col.endswith("_goals"):
            raise ValidationError(
                f"Row {row_number}: '{col}' must be a non-negative integer"
            )

    home_team = values["home_team"]
    away_team = values["away_team"]
    date = values["date"]

    home_goals = _parse_goals(values["home_goals"], "home_goals", row_number)
    away_goals = _parse_goals(values["away_goals"], "away_goals", row_number)

    metadata: dict[str, Any] = {}
    for name in fieldnames:
        if name in REQUIRED_COLUMNS:
            continue
        raw = row.get(name)
        if raw is not None:
            metadata[name] = raw.strip()

    return MatchResult(
        date=date,
        home_team=home_team,
        away_team=away_team,
        home_goals=home_goals,
        away_goals=away_goals,
        metadata=metadata,
    )


def _parse_goals(value: str, column: str, row_number: int) -> int:
    """Parse a goal value as a non-negative integer."""
    try:
        goals = int(value)
    except ValueError as exc:
        raise ValidationError(
            f"Row {row_number}: '{column}' must be an integer, got '{value}'"
        ) from exc
    if goals < 0:
        raise ValidationError(
            f"Row {row_number}: '{column}' must be non-negative, got {goals}"
        )
    return goals


def write_standings(standings: list[Standing]) -> str:
    """Format a list of standings as CSV text.

    Args:
        standings: Ordered list of Standing rows.

    Returns:
        CSV text with a header row followed by one row per standing.
    """
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for standing in standings:
        writer.writerow(
            {
                "position": standing.position,
                "team": standing.team,
                "played": standing.played,
                "won": standing.won,
                "drawn": standing.drawn,
                "lost": standing.lost,
                "goals_for": standing.goals_for,
                "goals_against": standing.goals_against,
                "goal_average": _format_goal_average(standing.goal_average),
                "goal_difference": standing.goal_difference,
                "points": standing.points,
            }
        )
    return output.getvalue()


def _format_goal_average(value: float) -> str:
    """Format goal average with two decimals, or 'inf' for positive infinity."""
    if math.isinf(value):
        return "inf"
    return f"{value:.2f}"
