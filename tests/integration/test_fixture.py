"""Integration test for the included English First Division 1974/75 fixture."""

import os
import subprocess
import sys
from pathlib import Path


_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_INPUT_FILE = _PROJECT_ROOT / "data" / "input" / "english_first_division_1974_75_week_10_results.csv"
_EXPECTED_OUTPUT_FILE = _PROJECT_ROOT / "data" / "output" / "english_first_division_1974_75_week_10_standings.csv"
_CLI_ENV = {**os.environ, "PYTHONPATH": str(_PROJECT_ROOT / "src")}


def test_fixture_produces_expected_output() -> None:
    """The CLI produces the expected standings from the included fixture."""
    assert _INPUT_FILE.exists(), "Input fixture must exist"
    assert _EXPECTED_OUTPUT_FILE.exists(), "Expected output fixture must exist"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "standings",
            "calculate",
            "--input",
            str(_INPUT_FILE),
            "--ruleset",
            "english-first-division-1974-75",
        ],
        capture_output=True,
        text=True,
        env=_CLI_ENV,
    )
    assert result.returncode == 0
    assert result.stdout == _EXPECTED_OUTPUT_FILE.read_text()
