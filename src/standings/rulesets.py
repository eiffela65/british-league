"""Configurable football league rulesets."""

from __future__ import annotations

from typing import Protocol

from standings.models import TeamRecord


class Ruleset(Protocol):
    """Protocol for football league ranking rulesets."""

    def name(self) -> str:
        """Return a kebab-case identifier for the ruleset."""
        ...

    def description(self) -> str:
        """Return a human-readable description of the ruleset."""
        ...

    def points_for_win(self) -> int:
        """Points awarded for a win."""
        ...

    def points_for_draw(self) -> int:
        """Points awarded for a draw."""
        ...

    def points_for_loss(self) -> int:
        """Points awarded for a loss."""
        ...

    def points_for(self, record: TeamRecord) -> int:
        """Return the total points for a team record."""
        ...

    def ranking_key(self, record: TeamRecord) -> tuple:
        """Return a comparable ranking key for the given team record.

        The key is sorted in ascending order. Fields that should rank higher
        (e.g., points) are negated; the final fallback uses team name ascending.
        """
        ...


class EnglishFirstDivision1974_75Ruleset:
    """Historical ruleset for the English First Division 1974/75 season.

    A win is worth 2 points, a draw 1 point, and a loss 0 points.
    Teams are ranked by points, then goal average, then goals scored.
    Goal difference is included for informational purposes only.
    """

    def name(self) -> str:
        return "english-first-division-1974-75"

    def description(self) -> str:
        return (
            "English First Division 1974/75: 2 points for a win, 1 for a draw, "
            "ranked by points, goal average, and goals scored."
        )

    def points_for_win(self) -> int:
        return 2

    def points_for_draw(self) -> int:
        return 1

    def points_for_loss(self) -> int:
        return 0

    def points_for(self, record: TeamRecord) -> int:
        return (
            record.won * self.points_for_win()
            + record.drawn * self.points_for_draw()
            + record.lost * self.points_for_loss()
        )

    def ranking_key(self, record: TeamRecord) -> tuple:
        points = self.points_for(record)
        return (
            -points,
            -record.goal_average,
            -record.goals_for,
            record.team,
        )


# Registry of concrete rulesets by name.
_RULESETS: dict[str, Ruleset] = {
    EnglishFirstDivision1974_75Ruleset().name(): EnglishFirstDivision1974_75Ruleset(),
}


def list_rulesets() -> list[Ruleset]:
    """Return all registered rulesets."""
    return list(_RULESETS.values())


def get_ruleset(name: str) -> Ruleset:
    """Return the ruleset with the given name.

    Raises:
        KeyError: If no ruleset is registered with the given name.
    """
    if name not in _RULESETS:
        raise KeyError(f"Unknown ruleset: {name}")
    return _RULESETS[name]
