## Why

The project requires a production-ready command-line application that calculates a football league standing table from match results provided as CSV input.

The immediate use case is to compute the English First Division standings through the 10th week of the 1974/75 season, applying the historical ranking rules used at that time rather than modern football rules.

This change also serves as a demonstration of Spec-Driven Development, Test-Driven Development, SOLID principles, Python 3.12, documented Python code, automated testing, and reproducible input/output artifacts.

## What Changes

* Introduce a Python 3.12 command-line application for calculating football league standings from CSV match results.
* Add CSV input parsing and validation for match-result rows with required fields `date,home_team,away_team,home_goals,away_goals` and optional metadata columns.
* Add a match-result domain model and a team-statistics aggregation engine.
* Implement an English First Division 1974/75 ruleset that ranks teams by points, then goal average, then goals scored.
* Add CSV output formatting that produces a conventional league standing table.
* Add a documented CLI supporting both file-based and stdin/stdout execution.
* Include the input CSV fixture for the 1974/75 English First Division week 10 match results.
* Include the generated output CSV fixture for the calculated standings.
* Add automated unit and integration tests covering parsing, validation, calculation, formatting, and CLI execution.
* Update README documentation with setup, execution, testing, input/output formats, assumptions, limitations, and OpenSpec workflow commands.

## Capabilities

### New Capabilities

* `csv-input-parsing`: Parse and validate football match results from CSV input, including required fields, non-negative goals, and normalized team names.
* `match-result`: Represent a single football match result with home team, away team, goals scored, and optional metadata.
* `standings-calculation`: Calculate team-level league statistics, including played, won, drawn, lost, goals for, goals against, points, goal average, and goal difference.
* `ruleset-english-first-division-1974-75`: Apply the historical English First Division 1974/75 ranking rules: 2 points for a win, 1 point for a draw, 0 points for a loss, with ties broken by goal average and then goals scored.
* `csv-output-formatting`: Format the final league standing table as CSV with conventional columns including position, team, played, won, drawn, lost, goals for, goals against, goal average, goal difference, and points.
* `cli`: Provide a documented command-line interface that supports file-based input/output and stdin/stdout usage, with clear help text and non-zero exit codes on failure.

### Modified Capabilities

* None.

## Historical Assumptions

The English First Division 1974/75 ruleset MUST use historical ranking rules rather than modern football league ranking rules.

For this PoC, the ruleset assumes:

* A win is worth 2 points.
* A draw is worth 1 point.
* A loss is worth 0 points.
* Teams are ranked by points.
* Teams tied on points are ranked by goal average.
* Goal average is calculated as goals scored divided by goals conceded.
* Teams still tied after goal average are ranked by goals scored.
* Goal difference MAY be included as an informational output column.
* Goal difference MUST NOT be used as the primary tiebreaker for the 1974/75 ruleset.

The implementation MUST clearly separate official historical ranking rules from deterministic software fallback rules.

## Scope

This change includes:

* A reusable standings calculation engine.
* A historical English First Division 1974/75 ruleset.
* CSV input support.
* CSV output support.
* CLI execution.
* Unit tests.
* Integration tests.
* Input fixture.
* Output fixture.
* README documentation.
* OpenSpec artifacts.
* Repository-level `AGENTS.md`.

## Non-Goals

This change will NOT implement a graphical user interface.

This change will NOT connect to live sports APIs.

This change will NOT scrape historical match data at runtime.

This change will NOT introduce a database or persistent storage layer.

This change will NOT implement every football league ruleset.

This change will NOT treat modern goal difference rules as the default for the 1974/75 historical calculation.

This change will NOT commit installed third-party packages, virtual environments, or generated dependency directories.

## Input and Output Artifacts

The submission MUST include the input CSV file used to calculate the English First Division 1974/75 week 10 standings.

The submission MUST include the generated output CSV file containing the calculated standings.

Recommended artifact locations are:

```text
data/input/english_first_division_1974_75_week_10_results.csv
data/output/english_first_division_1974_75_week_10_standings.csv
```

The README MUST document how to regenerate the output CSV from the input CSV.

## Testing Expectations

The project MUST follow Test-Driven Development.

Automated tests MUST be included in the submission.

Unit tests MUST cover:

* CSV row parsing.
* Input validation.
* Match-result modeling.
* Team-statistics aggregation.
* Points calculation.
* Goal average calculation.
* Ranking behavior.
* CSV output formatting.

Integration tests MUST cover:

* CLI execution.
* File-based input.
* File-based output.
* Stdin/stdout execution where supported.
* Invalid input handling.
* Non-zero exit codes on validation failure.

Tests MUST be deterministic.

Tests MUST NOT require network access.

## Impact

* Adds a new Python package under `src/` following the project structure recommended by the repository standards.
* Introduces `pyproject.toml` as the primary project configuration file if not already present.
* Adds input fixture under `data/input/`.
* Adds generated output fixture under `data/output/`.
* Adds unit tests under `tests/unit/`.
* Adds integration tests under `tests/integration/`.
* Updates `README.md` with setup, execution, testing, input/output formats, assumptions, limitations, and OpenSpec workflow documentation.
* No external APIs, databases, or graphical interfaces are introduced.

## Risks and Open Questions

### Definition of Week 10

The phrase “10th week of the 1974/75 season” may be interpreted in different ways.

The project MUST document the chosen interpretation before finalizing the historical input fixture.

Possible interpretations include:

* Fixtures played through matchweek 10.
* Fixtures played through the 10th calendar week of the season.
* Standings after each team has played approximately 10 league matches.

### Historical Fixture Accuracy

The quality of the calculated standings depends on the accuracy and completeness of the input CSV fixture.

The application MUST calculate standings from the provided fixture.

The fixture preparation process SHOULD be documented in the README.

### Goal Average Edge Cases

If a team has conceded zero goals, goal average cannot be calculated using normal division.

The design and specification MUST define deterministic behavior for this case.

### Deterministic Fallback Ranking

Historical rules may not fully define every possible tie scenario.

The application SHOULD define a deterministic fallback ranking rule, such as team name ascending, while documenting that this is a software fallback rather than an official historical rule.

## Acceptance Criteria

This change is complete when:

1. The OpenSpec proposal, design, specification, and tasks exist.
2. The repository includes `AGENTS.md`.
3. The application runs on Python 3.12.
4. The application can read match results from CSV input.
5. The application can produce a league standing table as CSV output.
6. The application supports file-based input and output.
7. The application supports stdin/stdout when required by the specification.
8. The English First Division 1974/75 ruleset is implemented.
9. The historical ruleset ranks teams by points, goal average, and goals scored.
10. Goal difference is not used as the primary historical tiebreaker.
11. The input CSV fixture is included in the repository.
12. The generated output CSV fixture is included in the repository.
13. Unit tests are included and pass.
14. Integration tests are included and pass.
15. The README documents setup, execution, testing, input/output formats, assumptions, limitations, and output regeneration.
16. The OpenSpec change validates successfully.
