"""Integration tests for Docker-based execution of the standings CLI."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest


_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_IMAGE_TAG = "british-league-test"


def _docker_available() -> bool:
    return shutil.which("docker") is not None


@pytest.mark.skipif(not _docker_available(), reason="Docker is not available")
class TestDocker:
    """Integration tests for the containerized CLI."""

    @classmethod
    def setup_class(cls) -> None:
        build = subprocess.run(
            ["docker", "build", "-t", _IMAGE_TAG, str(_PROJECT_ROOT)],
            capture_output=True,
            text=True,
        )
        if build.returncode != 0:
            raise RuntimeError(f"Failed to build Docker image: {build.stderr}")

    def test_file_based_execution_with_mounted_data(self, tmp_path: Path) -> None:
        input_file = tmp_path / "input.csv"
        output_file = tmp_path / "output.csv"
        input_file.write_text(
            "date,home_team,away_team,home_goals,away_goals\n"
            "1974-08-17,Birmingham City,Middlesbrough,0,3\n"
        )
        result = subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "-v",
                f"{tmp_path}:/app/data",
                _IMAGE_TAG,
                "calculate",
                "--input",
                "/app/data/input.csv",
                "--output",
                "/app/data/output.csv",
                "--ruleset",
                "english-first-division-1974-75",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stderr
        assert output_file.exists()
        output = output_file.read_text()
        assert "position,team,played,won,drawn,lost" in output
        assert "Middlesbrough,1,1,0,0,3,0,inf,3,2" in output.replace("\n", "")

    def test_stdin_stdout_execution(self, tmp_path: Path) -> None:
        input_text = "date,home_team,away_team,home_goals,away_goals\n1974-08-17,Birmingham City,Middlesbrough,0,3\n"
        result = subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "-i",
                _IMAGE_TAG,
                "calculate",
                "--ruleset",
                "english-first-division-1974-75",
            ],
            input=input_text,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stderr
        assert "position,team,played,won,drawn,lost" in result.stdout
        assert "Middlesbrough,1,1,0,0,3,0,inf,3,2" in result.stdout.replace("\n", "")
