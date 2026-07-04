## 1. Project Setup

- [x] 1.1 Create `src/standings/` package with `__init__.py` and `__main__.py`.
- [x] 1.2 Create `pyproject.toml` with Python 3.12 requirement and package metadata.
- [x] 1.3 Create `tests/unit/` and `tests/integration/` directories with `__init__.py` files.
- [x] 1.4 Create `data/input/` and `data/output/` directories for fixtures.

## 2. Domain Models and Exceptions

- [x] 2.1 Implement `MatchResult` value object with validation and outcome helpers.
- [x] 2.2 Implement `TeamRecord` accumulator with methods to update from match results, including goals for, goals against, goal difference, and points.
- [x] 2.3 Implement `Standing` value object for final ranked table rows.
- [x] 2.4 Add domain-specific exceptions for validation and runtime errors.
- [x] 2.5 Write unit tests for model creation, validation, outcome helpers, and goal difference calculation.

## 3. CSV Input Parsing

- [x] 3.1 Implement CSV reader that parses rows into `MatchResult` objects.
- [x] 3.2 Validate required fields (`date`, `home_team`, `away_team`, `home_goals`, `away_goals`).
- [x] 3.3 Validate that goals are non-negative integers.
- [x] 3.4 Normalize whitespace in team names while preserving original spelling.
- [x] 3.5 Preserve optional metadata columns (`competition`, `season`, `week`, `source`).
- [x] 3.6 Write unit tests for valid parsing, missing fields, invalid goals, whitespace normalization, and one match result per input line.

## 4. Rulesets

- [x] 4.1 Define `Ruleset` protocol with points, ranking key, name, and description.
- [x] 4.2 Implement `EnglishFirstDivision1974_75Ruleset` with 2/1/0 points and points-goal_average-goals_scored tiebreakers.
- [x] 4.3 Ensure the ranking key uses the exact floating-point goal average value, not the rounded CSV display value.
- [x] 4.4 Register available rulesets so the CLI can resolve them by name.
- [x] 4.5 Write unit tests for points allocation and ranking key behavior, including exact goal average tiebreakers.

## 5. Standings Calculation

- [x] 5.1 Implement calculation engine that aggregates `TeamRecord` instances from a list of matches.
- [x] 5.2 Implement goal average calculation with a deterministic sentinel for zero goals conceded.
- [x] 5.3 Calculate goal difference as an informational statistic for each team.
- [x] 5.4 Rank teams using the exact goal average values from the selected ruleset and a deterministic fallback by team name.
- [x] 5.5 Assign final positions to each ranked team.
- [x] 5.6 Write unit tests for aggregation, goal average, goal difference, ranking, tiebreakers, and fallback ordering.

## 6. CSV Output Formatting

- [x] 6.1 Implement CSV writer that produces the standing table header.
- [x] 6.2 Format each standing row with position, team, played, won, drawn, lost, goals for, goals against, goal average, goal difference, and points.
- [x] 6.3 Format goal average deterministically for finite and sentinel values, rounding only for display without affecting ranking.
- [x] 6.4 Write unit tests for header, row formatting, deterministic ordering, and conventional league table output format.

## 7. Command-Line Interface

- [x] 7.1 Implement `argparse` CLI with a `calculate` subcommand.
- [x] 7.2 Add `--input`, `--output`, and `--ruleset` options.
- [x] 7.3 Support stdin when `--input` is omitted and stdout when `--output` is omitted.
- [x] 7.4 Return exit code `0` on success and non-zero on validation or runtime errors.
- [x] 7.5 Provide useful help text including available rulesets.
- [x] 7.6 Write integration tests for file-based and stdin/stdout execution, plus error cases.

## 8. Fixtures and End-to-End Output

- [x] 8.1 Define the interpretation of "week 10" for the 1974/75 season and document it in the README.
- [x] 8.2 Prepare the English First Division 1974/75 week 10 input CSV fixture as a text CSV file with one match result per line.
- [x] 8.3 Generate the expected output CSV fixture using the CLI as a conventional league standing table.
- [x] 8.4 Include the input and output CSV fixtures in the repository submission.
- [x] 8.5 Document how to regenerate the output fixture in the README.
- [x] 8.6 Add integration tests that verify the fixture produces the expected output.

## 9. Documentation and Validation

- [x] 9.1 Update `README.md` with project purpose, historical rules, setup, execution, testing, and Docker instructions.
- [x] 9.2 Document input CSV format, output CSV format, assumptions, and known limitations.
- [x] 9.3 Document OpenSpec workflow commands and how to regenerate the output CSV fixture.
- [x] 9.4 Run the full unit and integration test suite and verify all tests pass.
- [x] 9.5 Run formatting, linting, and type checking if configured.
- [x] 9.6 Run `openspec validate "implement-english-first-division-standings-cli" --type change` and resolve any issues.

## 10. Docker Containerization

- [x] 10.1 Create a `Dockerfile` using Python 3.12 that packages the application.
- [x] 10.2 Configure the container image to set `PYTHONPATH` for the `standings` module.
- [x] 10.3 Run the container as a non-root user and avoid bundling committed packages.
- [x] 10.4 Add integration tests for file-based execution with mounted `data/` directory.
- [x] 10.5 Add integration tests for stdin/stdout execution through the container.
- [x] 10.6 Document Docker build and run commands in the README.
