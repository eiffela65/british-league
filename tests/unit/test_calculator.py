"""Unit tests for the standings calculation engine."""

import math

from standings.calculator import calculate_standings
from standings.models import MatchResult
from standings.rulesets import EnglishFirstDivision1974_75Ruleset


class TestCalculateStandings:
    """Tests for the calculate_standings function."""

    def test_single_match(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=2,
                away_goals=1,
            )
        ]
        standings = calculate_standings(matches, ruleset)
        assert len(standings) == 2
        assert standings[0].team == "Liverpool"
        assert standings[0].points == 2
        assert standings[0].position == 1
        assert standings[1].team == "Arsenal"
        assert standings[1].points == 0
        assert standings[1].position == 2

    def test_ranks_by_points_then_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=2,
                away_goals=1,
            ),
            MatchResult(
                date="1974-09-07",
                home_team="Arsenal",
                away_team="Chelsea",
                home_goals=2,
                away_goals=0,
            ),
        ]
        standings = calculate_standings(matches, ruleset)
        teams = [s.team for s in standings]
        # Liverpool and Arsenal are tied on points; Liverpool has higher goal average.
        assert teams.index("Liverpool") < teams.index("Arsenal")
        assert teams.index("Arsenal") < teams.index("Chelsea")

    def test_tiebreak_by_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=3,
                away_goals=1,
            ),
            MatchResult(
                date="1974-09-07",
                home_team="Arsenal",
                away_team="Liverpool",
                home_goals=2,
                away_goals=1,
            ),
        ]
        standings = calculate_standings(matches, ruleset)
        assert standings[0].team == "Liverpool"
        assert standings[0].points == standings[1].points
        assert standings[0].goal_average > standings[1].goal_average

    def test_goal_difference_is_informational(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=8,
                away_goals=4,
            ),
            MatchResult(
                date="1974-09-07",
                home_team="Arsenal",
                away_team="Liverpool",
                home_goals=2,
                away_goals=1,
            ),
        ]
        standings = calculate_standings(matches, ruleset)
        liverpool = next(s for s in standings if s.team == "Liverpool")
        arsenal = next(s for s in standings if s.team == "Arsenal")
        # Liverpool ranks higher because of higher goal average despite Arsenal's higher goal difference.
        assert liverpool.position < arsenal.position
        assert liverpool.goal_average > arsenal.goal_average

    def test_zero_conceded_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=3,
                away_goals=0,
            ),
            MatchResult(
                date="1974-09-07",
                home_team="Arsenal",
                away_team="Chelsea",
                home_goals=4,
                away_goals=1,
            ),
        ]
        standings = calculate_standings(matches, ruleset)
        liverpool = next(s for s in standings if s.team == "Liverpool")
        assert liverpool.goal_average == math.inf

    def test_team_name_fallback_for_complete_tie(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult(
                date="1974-08-31",
                home_team="Liverpool",
                away_team="Arsenal",
                home_goals=1,
                away_goals=1,
            ),
        ]
        standings = calculate_standings(matches, ruleset)
        assert standings[0].team == "Arsenal"
        assert standings[1].team == "Liverpool"

    def test_multiple_teams_sorted(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        matches = [
            MatchResult("1974-08-31", "A", "B", 3, 0),
            MatchResult("1974-09-07", "B", "C", 0, 1),
            MatchResult("1974-09-14", "C", "A", 0, 2),
        ]
        standings = calculate_standings(matches, ruleset)
        assert [s.team for s in standings] == ["A", "C", "B"]
        assert [s.position for s in standings] == [1, 2, 3]
