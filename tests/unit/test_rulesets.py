"""Unit tests for football league rulesets."""

import math

import pytest

from standings.models import TeamRecord
from standings.rulesets import (
    EnglishFirstDivision1974_75Ruleset,
    get_ruleset,
    list_rulesets,
)


class TestEnglishFirstDivision1974_75Ruleset:
    """Tests for the English First Division 1974/75 ruleset."""

    def test_name(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        assert ruleset.name() == "english-first-division-1974-75"

    def test_description(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        assert "1974/75" in ruleset.description()

    def test_points_for_win(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        assert ruleset.points_for_win() == 2

    def test_points_for_draw(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        assert ruleset.points_for_draw() == 1

    def test_points_for_loss(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        assert ruleset.points_for_loss() == 0

    def test_points_for_record(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        record = TeamRecord("Liverpool")
        record.add_match(2, 1)
        record.add_match(1, 1)
        record.add_match(0, 1)
        assert ruleset.points_for(record) == 3

    def test_ranking_key_higher_points_ranks_first(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(2, 0)
        second = TeamRecord("Arsenal")
        second.add_match(0, 1)
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_goal_average_breaks_tie(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(2, 1)
        second = TeamRecord("Arsenal")
        second.add_match(3, 2)
        assert ruleset.points_for(first) == ruleset.points_for(second)
        assert first.goal_average > second.goal_average
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_goals_scored_breaks_tie_after_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(4, 2)
        second = TeamRecord("Arsenal")
        second.add_match(2, 1)
        assert ruleset.points_for(first) == ruleset.points_for(second)
        assert first.goal_average == second.goal_average
        assert first.goals_for > second.goals_for
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_team_name_fallback(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Arsenal")
        first.add_match(1, 1)
        second = TeamRecord("Liverpool")
        second.add_match(1, 1)
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_prefers_goal_average_over_goal_difference(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(8, 4)
        second = TeamRecord("Arsenal")
        second.add_match(4, 1)
        assert ruleset.points_for(first) == ruleset.points_for(second)
        assert first.goal_difference > second.goal_difference
        assert first.goal_average < second.goal_average
        assert ruleset.ranking_key(second) < ruleset.ranking_key(first)

    def test_ranking_key_zero_conceded_is_best_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(3, 0)
        second = TeamRecord("Arsenal")
        second.add_match(4, 1)
        assert ruleset.points_for(first) == ruleset.points_for(second)
        assert first.goal_average == math.inf
        assert second.goal_average == 4.0
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_uses_exact_goal_average_not_csv_rounded_value(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        first = TeamRecord("Liverpool")
        first.add_match(4, 3)
        second = TeamRecord("Arsenal")
        second.add_match(133, 100)
        assert ruleset.points_for(first) == ruleset.points_for(second)
        assert first.goal_average > second.goal_average
        # Both round to "1.33" in the CSV output, but the exact values differ.
        assert round(first.goal_average, 2) == round(second.goal_average, 2)
        assert ruleset.ranking_key(first) < ruleset.ranking_key(second)

    def test_ranking_key_middlesbrough_above_liverpool_on_exact_goal_average(self) -> None:
        ruleset = EnglishFirstDivision1974_75Ruleset()
        middlesbrough = TeamRecord("Middlesbrough")
        middlesbrough.add_match(15, 7)
        liverpool = TeamRecord("Liverpool")
        liverpool.add_match(17, 8)
        assert ruleset.points_for(middlesbrough) == ruleset.points_for(liverpool)
        assert middlesbrough.goal_average == 15 / 7
        assert liverpool.goal_average == 17 / 8
        # Exact goal averages: 15/7 = 2.142857..., 17/8 = 2.125.
        assert middlesbrough.goal_average > liverpool.goal_average
        # CSV rounds both to two decimals (2.14 and 2.12), but ranking uses the exact values.
        assert round(middlesbrough.goal_average, 2) == 2.14
        assert round(liverpool.goal_average, 2) == 2.12
        assert ruleset.ranking_key(middlesbrough) < ruleset.ranking_key(liverpool)


class TestRulesetRegistry:
    """Tests for the ruleset registry."""

    def test_list_rulesets_includes_historical_ruleset(self) -> None:
        rulesets = list_rulesets()
        names = [r.name() for r in rulesets]
        assert "english-first-division-1974-75" in names

    def test_get_ruleset(self) -> None:
        ruleset = get_ruleset("english-first-division-1974-75")
        assert ruleset.name() == "english-first-division-1974-75"

    def test_get_unknown_ruleset_raises(self) -> None:
        with pytest.raises(KeyError, match="Unknown ruleset"):
            get_ruleset("modern-premier-league")
