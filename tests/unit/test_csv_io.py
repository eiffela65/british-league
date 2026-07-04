"""Unit tests for CSV input parsing."""

import pytest

from standings.csv_io import read_matches, write_standings
from standings.exceptions import ValidationError
from standings.models import MatchResult, Standing


class TestReadMatches:
    """Tests for the CSV match-result reader."""

    def test_parse_valid_row(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,2,1\n"
        matches = read_matches(csv_text)
        assert len(matches) == 1
        match = matches[0]
        assert match == MatchResult(
            date="1974-08-31",
            home_team="Liverpool",
            away_team="Arsenal",
            home_goals=2,
            away_goals=1,
        )

    def test_parse_multiple_rows(self) -> None:
        csv_text = (
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-31,Liverpool,Arsenal,2,1\n"
            "1974-09-07,Chelsea,Everton,0,0\n"
        )
        matches = read_matches(csv_text)
        assert len(matches) == 2
        assert matches[0].home_team == "Liverpool"
        assert matches[1].away_team == "Everton"

    def test_input_csv_contains_one_game_per_line(self) -> None:
        csv_text = (
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-31,Liverpool,Arsenal,2,1\n"
            "1974-09-07,Chelsea,Everton,0,0\n"
            "1974-09-14,Manchester City,Leeds United,1,0\n"
        )
        matches = read_matches(csv_text)
        assert len(matches) == 3
        assert matches[0].home_team == "Liverpool"
        assert matches[1].home_team == "Chelsea"
        assert matches[2].home_team == "Manchester City"

    def test_missing_required_column(self) -> None:
        csv_text = "date,home_team,away_team,home_goals\n1974-08-31,Liverpool,Arsenal,2\n"
        with pytest.raises(ValidationError, match="Missing required columns"):
            read_matches(csv_text)

    def test_empty_header(self) -> None:
        with pytest.raises(ValidationError, match="empty or has no header"):
            read_matches("")

    def test_missing_home_team(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,,Arsenal,2,1\n"
        with pytest.raises(ValidationError, match="home_team"):
            read_matches(csv_text)

    def test_missing_away_team(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,,2,1\n"
        with pytest.raises(ValidationError, match="away_team"):
            read_matches(csv_text)

    def test_missing_home_goals(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,,1\n"
        with pytest.raises(ValidationError, match="home_goals"):
            read_matches(csv_text)

    def test_missing_away_goals(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,2,\n"
        with pytest.raises(ValidationError, match="away_goals"):
            read_matches(csv_text)

    def test_negative_home_goals(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,-1,1\n"
        with pytest.raises(ValidationError, match="non-negative"):
            read_matches(csv_text)

    def test_negative_away_goals(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,2,-1\n"
        with pytest.raises(ValidationError, match="non-negative"):
            read_matches(csv_text)

    def test_non_integer_home_goals(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,two,1\n"
        with pytest.raises(ValidationError, match="integer"):
            read_matches(csv_text)

    def test_normalizes_whitespace_in_team_names(self) -> None:
        csv_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,  Liverpool  , Manchester City ,2,1\n"
        matches = read_matches(csv_text)
        assert matches[0].home_team == "Liverpool"
        assert matches[0].away_team == "Manchester City"

    def test_preserves_optional_metadata(self) -> None:
        csv_text = (
            "date,home_team,away_team,home_goals,away_goals,competition,season,week,source\n"
            "1974-08-31,Liverpool,Arsenal,2,1,First Division,1974-75,10,BBC\n"
        )
        matches = read_matches(csv_text)
        assert matches[0].metadata == {
            "competition": "First Division",
            "season": "1974-75",
            "week": "10",
            "source": "BBC",
        }

    def test_ignores_unknown_columns_as_metadata(self) -> None:
        csv_text = (
            "date,home_team,away_team,home_goals,away_goals,venue\n"
            "1974-08-31,Liverpool,Arsenal,2,1,Anfield\n"
        )
        matches = read_matches(csv_text)
        assert matches[0].metadata == {"venue": "Anfield"}


class TestWriteStandings:
    """Tests for the CSV standings writer."""

    def test_header_row(self) -> None:
        csv_text = write_standings([])
        assert csv_text.strip() == "position,team,played,won,drawn,lost,goals_for,goals_against,goal_average,goal_difference,points"

    def test_single_row(self) -> None:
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
        csv_text = write_standings([standing])
        lines = csv_text.strip().split("\n")
        assert len(lines) == 2
        assert lines[1] == "1,Liverpool,10,6,3,1,20,10,2.00,10,15"

    def test_output_csv_is_conventional_league_table(self) -> None:
        first = Standing(
            position=1,
            team="Liverpool",
            played=2,
            won=2,
            drawn=0,
            lost=0,
            goals_for=4,
            goals_against=1,
            goal_average=4.0,
            goal_difference=3,
            points=4,
        )
        second = Standing(
            position=2,
            team="Arsenal",
            played=2,
            won=1,
            drawn=0,
            lost=1,
            goals_for=2,
            goals_against=2,
            goal_average=1.0,
            goal_difference=0,
            points=2,
        )
        csv_text = write_standings([first, second])
        lines = csv_text.strip().split("\n")
        assert lines[0] == "position,team,played,won,drawn,lost,goals_for,goals_against,goal_average,goal_difference,points"
        assert lines[1] == "1,Liverpool,2,2,0,0,4,1,4.00,3,4"
        assert lines[2] == "2,Arsenal,2,1,0,1,2,2,1.00,0,2"

    def test_multiple_rows_preserve_order(self) -> None:
        first = Standing(
            position=1,
            team="Liverpool",
            played=1,
            won=1,
            drawn=0,
            lost=0,
            goals_for=2,
            goals_against=1,
            goal_average=2.0,
            goal_difference=1,
            points=2,
        )
        second = Standing(
            position=2,
            team="Arsenal",
            played=1,
            won=0,
            drawn=0,
            lost=1,
            goals_for=1,
            goals_against=2,
            goal_average=0.5,
            goal_difference=-1,
            points=0,
        )
        csv_text = write_standings([first, second])
        lines = csv_text.strip().split("\n")
        assert lines[1] == "1,Liverpool,1,1,0,0,2,1,2.00,1,2"
        assert lines[2] == "2,Arsenal,1,0,0,1,1,2,0.50,-1,0"

    def test_infinite_goal_average(self) -> None:
        standing = Standing(
            position=1,
            team="Liverpool",
            played=1,
            won=1,
            drawn=0,
            lost=0,
            goals_for=3,
            goals_against=0,
            goal_average=float("inf"),
            goal_difference=3,
            points=2,
        )
        csv_text = write_standings([standing])
        lines = csv_text.strip().split("\n")
        assert lines[1] == "1,Liverpool,1,1,0,0,3,0,inf,3,2"
