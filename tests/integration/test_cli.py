"""Integration tests for the standings CLI."""

import os
import subprocess
import sys
from pathlib import Path

import pytest


# Ensure the subprocess can locate the standings package.
_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_CLI_ENV = {**os.environ, "PYTHONPATH": str(_PROJECT_ROOT / "src")}


class TestCli:
    """Integration tests for the command-line interface."""

    def _run(self, args: list[str], *, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "standings", *args],
            input=input_text,
            capture_output=True,
            text=True,
            env=_CLI_ENV,
        )

    def test_file_based_execution(self, tmp_path: Path) -> None:
        input_file = tmp_path / "input.csv"
        output_file = tmp_path / "output.csv"
        input_file.write_text(
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-31,Liverpool,Arsenal,2,1\n"
        )
        result = self._run(
            [
                "calculate",
                "--input",
                str(input_file),
                "--output",
                str(output_file),
                "--ruleset",
                "english-first-division-1974-75",
            ]
        )
        assert result.returncode == 0
        assert output_file.exists()
        output = output_file.read_text()
        assert "position,team,played,won,drawn,lost" in output
        assert "Liverpool,1,1,0,0,2,1,2.00,1,2" in output.replace("\n", "")

    def test_stdin_stdout_execution(self, tmp_path: Path) -> None:
        input_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-31,Liverpool,Arsenal,2,1\n"
        result = self._run(
            ["calculate", "--ruleset", "english-first-division-1974-75"],
            input_text=input_text,
        )
        assert result.returncode == 0
        assert "position,team,played,won,drawn,lost" in result.stdout
        assert "Liverpool,1,1,0,0,2,1,2.00,1,2" in result.stdout.replace("\n", "")

    def test_help_includes_rulesets(self) -> None:
        result = self._run(["calculate", "--help"])
        assert result.returncode == 0
        assert "english-first-division-1974-75" in result.stdout

    def test_invalid_input_returns_non_zero(self, tmp_path: Path) -> None:
        input_file = tmp_path / "input.csv"
        output_file = tmp_path / "output.csv"
        input_file.write_text(
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-31,Liverpool,Arsenal,-1,1\n"
        )
        result = self._run(
            [
                "calculate",
                "--input",
                str(input_file),
                "--output",
                str(output_file),
                "--ruleset",
                "english-first-division-1974-75",
            ]
        )
        assert result.returncode != 0
        assert "Error:" in result.stderr

    def test_unknown_ruleset_returns_non_zero(self, tmp_path: Path) -> None:
        input_file = tmp_path / "input.csv"
        input_file.write_text(
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-31,Liverpool,Arsenal,2,1\n"
        )
        result = self._run(
            [
                "calculate",
                "--input",
                str(input_file),
                "--ruleset",
                "unknown-ruleset",
            ]
        )
        assert result.returncode != 0
        assert "Unknown ruleset" in result.stderr

    def test_missing_input_file_returns_non_zero(self, tmp_path: Path) -> None:
        result = self._run(
            [
                "calculate",
                "--input",
                str(tmp_path / "missing.csv"),
                "--ruleset",
                "english-first-division-1974-75",
            ]
        )
        assert result.returncode != 0
        assert "Input file not found" in result.stderr
