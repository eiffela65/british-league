"""Unit tests for standings domain models."""

import math

import pytest

from standings.exceptions import ValidationError
from standings.models import MatchResult, Outcome, Standing, TeamRecord


class TestMatchResult:
    """Tests for the MatchResult value object."""

    def test_create_match_result(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
        )
        assert match.home_team == "Liverpool"
        assert match.away_team == "Arsenal"
        assert match.home_goals == 2
        assert match.away_goals == 1

    def test_empty_home_team_raises_validation_error(self) -> None:
        with pytest.raises(ValidationError, match="home_team"):
            MatchResult(
                date="1974-08-31",
                home_team="",
                away_team="Arsenal",
                home_goals=2,
                away_goals=1,
            )

    def test_whitespace_only_home_team_raises_validation_error(self) -> None:
        with pytest.raises(ValidationError, match="home_team"):
            MatchResult(
                date="1974-08-31",
                home_team="   ",
                away_team="Arsenal",
                home_goals=2,
                away_goals=1,
            )

    def test_empty_away_team_raises_validation_error(self) -> None:
        with pytest.raises(ValidationError, match="away_team"):
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="",
                home_goals=2,
                away_goals=1,
            )

    def test_negative_home_goals_raises_validation_error(self) -> None:
        with pytest.raises(ValidationError, match="home_goals"):
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=-1,
                away_goals=1,
            )

    def test_negative_away_goals_raises_validation_error(self) -> None:
        with pytest.raises(ValidationError, match="away_goals"):
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=2,
                away_goals=-1,
            )

    def test_optional_metadata_is_preserved(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
            metadata={"competition": "First Division", "week": "10"},
        )
        assert match.metadata == {"competition": "First Division", "week": "10"}

    def test_outcome_home_win(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
        )
        assert match.outcome_for("Liverpool") == Outcome.WIN
        assert match.outcome_for("Arsenal") == Outcome.LOSS

    def test_outcome_away_win(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=0,
            away_goals=2,
        )
        assert match.outcome_for("Liverpool") == Outcome.LOSS
        assert match.outcome_for("Arsenal") == Outcome.WIN

    def test_outcome_draw(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=1,
            away_goals=1,
        )
        assert match.outcome_for("Liverpool") == Outcome.DRAW
        assert match.outcome_for("Arsenal") == Outcome.DRAW

    def test_outcome_for_unknown_team_raises(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
        )
        with pytest.raises(ValidationError, match="did not participate"):
            match.outcome_for("Chelsea")

    def test_goals_for_and_against(self) -> None:
        match = MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
        )
        assert match.goals_for("Liverpool") == 2
        assert match.goals_against("Liverpool") == 1
        assert match.goals_for("Arsenal") == 1
        assert match.goals_against("Arsenal") == 2


class TestTeamRecord:
    """Tests for the TeamRecord accumulator."""

    def test_add_win(self) -> None:
        record = TeamRecord("Liverpool")
        record.add_match(2, 1)
        assert record.played == 1
        assert record.won == 1
        assert record.drawn == 0
        assert record.lost == 0
        assert record.goals_for == 2
        assert record.goals_against == 1
        assert record.goal_difference == 1

    def test_add_loss(self) -> None:
        record = TeamRecord("Arsenal")
        record.add_match(1, 3)
        assert record.played == 1
        assert record.won == 0
        assert record.drawn == 0
        assert record.lost == 1
        assert record.goals_for == 1
        assert record.goals_against == 3
        assert record.goal_difference == -2

    def test_add_draw(self) -> None:
        record = TeamRecord("Chelsea")
        record.add_match(0, 0)
        assert record.played == 1
        assert record.won == 0
        assert record.drawn == 1
        assert record.lost == 0
        assert record.goals_for == 0
        assert record.goals_against == 0
        assert record.goal_difference == 0

    def test_aggregate_multiple_matches(self) -> None:
        record = TeamRecord("Liverpool")
        record.add_match(2, 1)
        record.add_match(1, 1)
        record.add_match(0, 2)
        assert record.played == 3
        assert record.won == 1
        assert record.drawn == 1
        assert record.lost == 1
        assert record.goals_for == 3
        assert record.goals_against == 4
        assert record.goal_difference == -1

    def test_goal_average_finite(self) -> None:
        record = TeamRecord("Liverpool")
        record.add_match(4, 2)
        assert record.goal_average == 2.0

    def test_goal_average_zero_conceded(self) -> None:
        record = TeamRecord("Liverpool")
        record.add_match(3, 0)
        assert record.goal_average == float("inf")

    def test_goal_average_no_matches(self) -> None:
        record = TeamRecord("Liverpool")
        assert record.goal_average == 0.0


class TestStanding:
    """Tests for the Standing value object."""

    def test_create_standing(self) -> None:
        standing = Standing(
            position=1,
            team="Liverpool",
            played=10,
            won=6,
            drawn=3,
            lost=1,
            goals_for=20,
            goals_against=10,
            goal_average=2.0,
            goal_difference=10,
            points=15,
        )
        assert standing.position == 1
        assert standing.team == "Liverpool"
        assert standing.points == 15
        assert standing.goal_difference == 10
