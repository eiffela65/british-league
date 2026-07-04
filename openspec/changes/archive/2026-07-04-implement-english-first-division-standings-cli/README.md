# British League Standings CLI

A production-ready command-line application that calculates football league standing tables from CSV match results. The immediate use case is the English First Division standings through the 10th matchweek of the 1974/75 season, applying the historical ranking rules used at that time.

This project demonstrates Spec-Driven Development, Test-Driven Development, SOLID principles, Python 3.12, documented Python code, automated testing, and reproducible input/output artifacts.

## Historical Rules

The English First Division 1974/75 ruleset uses historical ranking rules rather than modern football rules:

- A win is worth **2 points**.
- A draw is worth **1 point**.
- A loss is worth **0 points**.
- Teams are ranked by total points.
- Teams tied on points are ranked by the exact **goal average** (`goals_for / goals_against`).
- The CSV output rounds goal average to two decimal places for display, but the ranking uses the exact floating-point value before rounding.
- Teams still tied after goal average are ranked by **goals scored**.
- **Goal difference** is included as an informational output column but is **not** used as the primary tiebreaker.
- A deterministic fallback (team name ascending) resolves any remaining ties. This is a software determinism rule, not an official historical rule.

## Setup

No external dependencies are required beyond Python 3.12. The project uses only the Python standard library.

```bash
# Verify Python version
python3 --version  # Should be 3.12.x

# Run tests
python3 -m pytest
```

Optional development dependencies are declared in `pyproject.toml`:

```bash
python3 -m pip install -e ".[dev]"
```

## Execution

### File-based input and output

```bash
PYTHONPATH=src python3 -m standings calculate \
  --input data/input/english_first_division_1974_75_week_10_results.csv \
  --output data/output/english_first_division_1974_75_week_10_standings.csv \
  --ruleset english-first-division-1974-75
```

### Standard input and standard output

```bash
cat data/input/english_first_division_1974_75_week_10_results.csv | \
  PYTHONPATH=src python3 -m standings calculate --ruleset english-first-division-1974-75
```

### Help

```bash
PYTHONPATH=src python3 -m standings calculate --help
```

## Docker

### Build the image

```bash
docker build -t british-league .
```

### Run with mounted CSV files

```bash
docker run --rm -v "$(pwd)/data:/app/data" british-league \
  calculate \
  --input /app/data/input/english_first_division_1974_75_week_10_results.csv \
  --output /app/data/output/english_first_division_1974_75_week_10_standings_file_based.csv \
  --ruleset english-first-division-1974-75
```

This writes the standings to `data/output/english_first_division_1974_75_week_10_standings_file_based.csv`.

### Run with stdin/stdout

```bash
cat data/input/english_first_division_1974_75_week_10_results.csv | \
  docker run --rm -i british-league \
  calculate \
  --ruleset english-first-division-1974-75 \
  > data/output/english_first_division_1974_75_week_10_standings_stdin.csv
```

This writes the standings to `data/output/english_first_division_1974_75_week_10_standings_stdin.csv`.

The image uses Python 3.12, runs as a non-root user, and does not bundle any committed installed packages or virtual environments.

## Input CSV Format

The input CSV must contain a header row with the following required columns:

```text
date,home_team,away_team,home_goals,away_goals
```

Optional metadata columns may be included, such as:

```text
competition,season,week,source
```

Each row represents one match result. The application validates required fields, rejects negative or non-integer goals, and normalizes whitespace in team names.

## Output CSV Format

The output CSV contains a standing table with the following columns:

```text
position,team,played,won,drawn,lost,goals_for,goals_against,goal_average,goal_difference,points
```

Rows are ordered by final league position according to the selected ruleset.

## Example

Input CSV (`data/input/english_first_division_1974_75_week_10_results.csv`), one game per line:

```csv
date,home_team,away_team,home_goals,away_goals,competition,season,source
1974-08-17,Birmingham City,Middlesbrough,0,3,English First Division,1974/75,seanelvidge/...
1974-08-17,Burnley,Wolverhampton Wanderers,1,2,English First Division,1974/75,seanelvidge/...
```

Output CSV (`data/output/english_first_division_1974_75_week_10_standings.csv`), conventional league table:

```csv
position,team,played,won,drawn,lost,goals_for,goals_against,goal_average,goal_difference,points
1,Ipswich Town,10,8,0,2,18,6,3.00,12,16
2,Newcastle United,10,6,2,2,19,14,1.36,5,14
3,Manchester City,10,6,2,2,14,11,1.27,3,14
```

## Testing

Run the full test suite:

```bash
python3 -m pytest
```

Run only unit tests:

```bash
python3 -m pytest tests/unit
```

Run only integration tests:

```bash
python3 -m pytest tests/integration
```

## Regenerate Output Fixture

After modifying the input fixture, regenerate the expected output fixture with:

```bash
mkdir -p data/output
PYTHONPATH=src python3 -m standings calculate \
  --input data/input/english_first_division_1974_75_week_10_results.csv \
  --output data/output/english_first_division_1974_75_week_10_standings.csv \
  --ruleset english-first-division-1974-75
```

## OpenSpec Workflow

This project uses OpenSpec for Spec-Driven Development.

```bash
# Check change status
openspec status --change "implement-english-first-division-standings-cli" --json

# Validate the change
openspec validate "implement-english-first-division-standings-cli" --type change --json

# Get implementation instructions
openspec instructions apply --change "implement-english-first-division-standings-cli" --json
```

## Assumptions

- "Week 10" is interpreted as the first 10 matchweeks of the season, meaning each team has played 10 matches by the end of the fixture.
- The fixture data is sourced from historical records of the English First Division 1974/75 season.
- Goal average for a team that has conceded zero goals is treated as positive infinity, ranking above any finite goal average.
- The final fallback tiebreaker (team name ascending) is a deterministic software rule, not an official historical ranking rule.

## Known Limitations

- Only one ruleset is implemented: `english-first-division-1974-75`.
- The CLI does not support live sports data ingestion, web APIs, or scraping.
- No database or persistent storage layer is included.
- The application does not handle every historical football rule beyond what is required for the 1974/75 English First Division standings calculation.
