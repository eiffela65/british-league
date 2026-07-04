"""Standings calculation engine for football league tables."""

from __future__ import annotations

from standings.models import MatchResult, Standing, TeamRecord
from standings.rulesets import Ruleset


def calculate_standings(matches: list[MatchResult], ruleset: Ruleset) -> list[Standing]:
    """Calculate the league standings for a list of matches.

    Args:
        matches: Validated match results.
        ruleset: Ruleset used to compute points and ranking order.

    Returns:
        A list of Standing objects ordered by final league position.
    """
    records: dict[str, TeamRecord] = {}

    for match in matches:
        for team in (match.home_team, match.away_team):
            records.setdefault(team, TeamRecord(team))

        home_record = records[match.home_team]
        away_record = records[match.away_team]
        home_record.add_match(match.home_goals, match.away_goals)
        away_record.add_match(match.away_goals, match.home_goals)

    sorted_records = sorted(records.values(), key=ruleset.ranking_key)

    standings: list[Standing] = []
    for position, record in enumerate(sorted_records, start=1):
        standings.append(
            Standing(
                position=position,
                team=record.team,
                played=record.played,
                won=record.won,
                drawn=record.drawn,
                lost=record.lost,
                goals_for=record.goals_for,
                goals_against=record.goals_against,
                goal_average=record.goal_average,
                goal_difference=record.goal_difference,
                points=ruleset.points_for(record),
            )
        )

    return standings
