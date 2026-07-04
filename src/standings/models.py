"""Domain models for football match results and league standings."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from standings.exceptions import ValidationError


class Outcome(Enum):
    """Result of a single match for one team."""

    WIN = "win"
    DRAW = "draw"
    LOSS = "loss"


@dataclass(frozen=True, slots=True)
class MatchResult:
    """Immutable representation of a single football match result.

    Attributes:
        date: Match date as a string.
        home_team: Name of the home team.
        away_team: Name of the away team.
        home_goals: Goals scored by the home team.
        away_goals: Goals scored by the away team.
        metadata: Optional additional columns from the input CSV.
    """

    date: str
    home_team: str
    away_team: str
    home_goals: int
    away_goals: int
    metadata: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.home_team or not self.home_team.strip():
            raise ValidationError("home_team must be a non-empty string")
        if not self.away_team or not self.away_team.strip():
            raise ValidationError("away_team must be a non-empty string")
        if self.home_goals < 0:
            raise ValidationError("home_goals must be a non-negative integer")
        if self.away_goals < 0:
            raise ValidationError("away_goals must be a non-negative integer")

    def outcome_for(self, team: str) -> Outcome:
        """Return the outcome for the given team (home or away)."""
        if team == self.home_team:
            if self.home_goals > self.away_goals:
                return Outcome.WIN
            if self.home_goals < self.away_goals:
                return Outcome.LOSS
            return Outcome.DRAW
        if team == self.away_team:
            if self.away_goals > self.home_goals:
                return Outcome.WIN
            if self.away_goals < self.home_goals:
                return Outcome.LOSS
            return Outcome.DRAW
        raise ValidationError(f"team '{team}' did not participate in this match")

    def goals_for(self, team: str) -> int:
        """Return goals scored by the given team."""
        if team == self.home_team:
            return self.home_goals
        if team == self.away_team:
            return self.away_goals
        raise ValidationError(f"team '{team}' did not participate in this match")

    def goals_against(self, team: str) -> int:
        """Return goals conceded by the given team."""
        if team == self.home_team:
            return self.away_goals
        if team == self.away_team:
            return self.home_goals
        raise ValidationError(f"team '{team}' did not participate in this match")


class TeamRecord:
    """Mutable accumulator for a single team's league statistics.

    Attributes:
        team: Team name.
        played: Matches played.
        won: Matches won.
        drawn: Matches drawn.
        lost: Matches lost.
        goals_for: Goals scored.
        goals_against: Goals conceded.
    """

    def __init__(self, team: str) -> None:
        self.team = team
        self.played = 0
        self.won = 0
        self.drawn = 0
        self.lost = 0
        self.goals_for = 0
        self.goals_against = 0

    def add_match(self, goals_for: int, goals_against: int) -> None:
        """Update the record with the result of one match.

        Args:
            goals_for: Goals scored by this team in the match.
            goals_against: Goals conceded by this team in the match.
        """
        self.played += 1
        self.goals_for += goals_for
        self.goals_against += goals_against
        if goals_for > goals_against:
            self.won += 1
        elif goals_for < goals_against:
            self.lost += 1
        else:
            self.drawn += 1

    @property
    def goal_difference(self) -> int:
        """Return goals_for - goals_against (informational only)."""
        return self.goals_for - self.goals_against

    @property
    def goal_average(self) -> float:
        """Return goals_for / goals_against.

        A team that has conceded zero goals receives positive infinity so that
        a perfect defensive record ranks above any finite goal average.
        A team that has not played (0/0) is defined as 0.0.
        """
        if self.goals_against == 0:
            if self.goals_for == 0:
                return 0.0
            return float("inf")
        return self.goals_for / self.goals_against


@dataclass(frozen=True, slots=True)
class Standing:
    """Immutable representation of one row in the final league table.

    Attributes:
        position: Final league position (1-based).
        team: Team name.
        played: Matches played.
        won: Matches won.
        drawn: Matches drawn.
        lost: Matches lost.
        goals_for: Goals scored.
        goals_against: Goals conceded.
        goal_average: Goals for divided by goals against.
        goal_difference: Goals for minus goals against.
        points: Total points.
    """

    position: int
    team: str
    played: int
    won: int
    drawn: int
    lost: int
    goals_for: int
    goals_against: int
    goal_average: float
    goal_difference: int
    points: int
