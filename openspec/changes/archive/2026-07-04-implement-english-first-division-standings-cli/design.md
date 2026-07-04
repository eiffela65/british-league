## Context

The repository follows Spec-Driven Development and Test-Driven Development with Python 3.12. The project currently has no production source code. This change introduces a standalone command-line application that calculates football league standings from CSV match results, starting with the English First Division 1974/75 ruleset and the standings through the 10th week of that season.

## Scope

This change will deliver:

- A reusable `standings` calculation engine in `src/standings/`.
- A concrete `EnglishFirstDivision1974_75Ruleset` implementing the historical ranking rules.
- CSV input parsing with validation for match-result rows.
- CSV output formatting for the final league table.
- A documented CLI supporting file-based and stdin/stdout execution.
- Unit tests covering parsing, validation, models, rulesets, calculation, and formatting.
- Integration tests covering CLI execution, file I/O, and error handling.
- An input CSV fixture at `data/input/english_first_division_1974_75_week_10_results.csv`.
- A generated output CSV fixture at `data/output/english_first_division_1974_75_week_10_standings.csv`.
- Updated `README.md` with setup, execution, testing, input/output formats, assumptions, limitations, and OpenSpec workflow commands.

## Goals / Non-Goals

**Goals:**

- Define a clean package structure that separates domain logic, rulesets, CSV adapters, and the CLI.
- Provide a configurable ruleset mechanism so future football ranking rules can be added without rewriting the core calculation engine.
- Keep the CLI as a thin adapter that delegates to domain components.
- Use only the Python standard library for CSV parsing and CLI handling unless a dependency is clearly justified.
- Support both file-based and stdin/stdout execution modes.
- Make the output deterministic and reproducible for the same input.

**Non-Goals:**

- No graphical user interface.
- No live sports data ingestion, web APIs, or scraping of historical match data at runtime.
- No database or persistent storage layer.
- No implementation of every football league ruleset; only the 1974/75 English First Division ruleset and a generic extension point.
- No use of modern goal difference rules as the default for the 1974/75 historical calculation.
- No committed installed packages, virtual environments, or generated dependency directories.
- No handling of every historical edge case outside the documented assumptions.

## Historical Rules Assumptions

The design is based on the following historical assumptions for the English First Division 1974/75 ruleset:

- A win is worth 2 points, a draw 1 point, and a loss 0 points.
- Teams are ranked by total points.
- Teams tied on points are ranked by goal average (`goals_for / goals_against`).
- Teams still tied after goal average are ranked by goals scored.
- Goal difference may be included as an informational output column but must not be used as the primary tiebreaker.
- A deterministic software fallback (team name ascending) resolves any remaining ties and is documented as a software determinism rule, not an official historical rule.

## Decisions

### Package structure

The source code will live under `src/standings/` with a layout that separates concerns:

```text
src/
  standings/
    __init__.py
    __main__.py
    cli.py           # Argument parsing and execution entry point
    csv_io.py        # CSV reading and writing adapters
    models.py        # MatchResult and StandingRecord domain models
    rulesets.py      # Ruleset protocol and concrete implementations
    calculator.py    # Standings calculation engine
    exceptions.py    # Domain-specific errors
```

**Rationale:** This keeps the domain model (`models`, `calculator`, `rulesets`) independent of CLI and file-system concerns, satisfying SOLID principles and making unit testing straightforward. The CLI module depends on the domain modules but not vice versa.

### Domain model

- `MatchResult`: immutable value object representing one match with `date`, `home_team`, `away_team`, `home_goals`, `away_goals`, and optional metadata.
- `TeamRecord`: mutable accumulator holding played, won, drawn, lost, goals_for, goals_against, and points for a single team.
- `Standing`: immutable value object for a final table row including position, team name, record, and calculated values.

**Rationale:** Small, focused models make unit tests easy and align with the Single Responsibility Principle. The `TeamRecord` is responsible for updating itself from a match result; the `Standing` represents the final, ranked output.

### Ruleset abstraction

A `Ruleset` protocol defines the operations needed for a football ranking system:

- `points_for_win()` and `points_for_draw()`.
- `ranking_key(record)` returning a tuple of comparable values (points, goal_average, goals_for, ...).
- `name()` and `description()` for CLI help and documentation.

A concrete `EnglishFirstDivision1974_75Ruleset` implements 2 points for a win, 1 for a draw, ranking by points, goal average, and goals scored. Future rulesets can be added as additional implementations.

**Rationale:** Encapsulating the rules in a dedicated component makes the calculation engine generic and open for extension. The 1974/75 rules are isolated and easy to test in isolation.

### Goal average handling

Goal average is calculated as `goals_for / goals_against` and stored as an exact floating-point value inside `TeamRecord`. When a team has conceded zero goals, the value is defined as a large sentinel value (e.g., positive infinity) so that a perfect defensive record ranks above any finite goal average. The ranking tuple uses this exact value.

The CSV output formatter rounds goal average to a fixed number of decimal places for readability, but the rounding is applied only when writing the output. The ranking decision uses the exact value before any rounding, so two teams whose goal averages round to the same display value are still ordered according to their exact values.

**Rationale:** Historical tables used goal average, and a division by zero must not crash the program. Using a sentinel keeps the team with zero goals conceded at the top of the goal-average tiebreaker. Separating ranking precision from display formatting prevents ties from being introduced or broken by output rounding.

### Deterministic fallback tiebreaker

If teams remain tied after points, goal average, and goals scored, the final tiebreaker is team name in ascending lexicographic order. This fallback is documented as a software determinism rule, not an official historical ranking rule.

**Rationale:** CSV output must be deterministic for testing and reproducibility. The official historical rules may not define all edge cases, so a stable fallback is required.

### CSV input validation

Input rows must contain the required fields `date`, `home_team`, `away_team`, `home_goals`, `away_goals`. Missing or empty team names, negative goal values, and non-integer goals are rejected with specific validation errors. Optional metadata columns (`competition`, `season`, `week`, `source`) are preserved but do not affect calculation.

**Rationale:** Strict validation prevents silent data corruption and produces clear error messages for CLI users. Normalizing whitespace in team names prevents duplicate entries caused by stray spaces.

### Input and output artifacts

Input and output fixtures are stored at fixed, documented paths:

```text
data/input/english_first_division_1974_75_week_10_results.csv
data/output/english_first_division_1974_75_week_10_standings.csv
```

The CLI will support both file-based execution (`--input`, `--output`) and stdin/stdout redirection. The README will document the exact command to regenerate the output fixture from the input fixture.

**Rationale:** Fixed paths make integration tests and documentation predictable. Keeping fixtures under `data/` separates input/output artifacts from source code and tests.

### Docker containerization

A `Dockerfile` will package the application using the official Python 3.12 image. The image will copy the `src/` directory and set `PYTHONPATH` so that the `standings` module is importable. It will run as a non-root user for security, and it will not bundle any committed installed packages or virtual environments.

**File-based execution:** The container will be invoked with the host `data/` directory mounted to `/app/data` inside the container. The user will pass the input and output paths relative to the container mount point.

```bash
docker build -t british-league .
docker run --rm -v "$(pwd)/data:/app/data" british-league \
  calculate --input /app/data/input/english_first_division_1974_75_week_10_results.csv \
  --output /app/data/output/english_first_division_1974_75_week_10_standings.csv \
  --ruleset english-first-division-1974-75
```

**Stdin/stdout execution:** When no input file is provided, the container will read from stdin and write to stdout.

```bash
cat data/input/english_first_division_1974_75_week_10_results.csv | \
  docker run --rm -i british-league \
  calculate --ruleset english-first-division-1974-75
```

**Rationale:** Docker provides a reproducible execution environment that isolates the application from the host Python installation. Using the official Python 3.12 image keeps the image small and aligns with the project runtime requirement. Mounting the host `data/` directory follows the same pattern used by the CLI and avoids embedding data inside the image.

### CLI design

The CLI module will use `argparse` and expose:

```bash
python -m standings calculate --input <path> --output <path> --ruleset <name>
python -m standings calculate --ruleset <name> < input.csv > output.csv
```

The `calculate` subcommand reads input, validates it, calculates standings, and writes output. Invalid input or unrecoverable errors result in a non-zero exit code and a clear stderr message. The CLI performs no core calculation logic itself; it delegates to `csv_io`, `calculator`, and `rulesets`.

**Rationale:** `argparse` is in the standard library and sufficient for a single subcommand. A thin CLI makes integration testing easy and keeps domain logic testable without a command-line framework.

## Testing Strategy

Tests will be written before production logic following Test-Driven Development.

- **Unit tests** will cover:
  - CSV row parsing and input validation.
  - `MatchResult` modeling, validation, and outcome helpers.
  - `TeamRecord` aggregation and update logic.
  - Points calculation and goal average handling.
  - Ranking behavior including tiebreakers and fallback ordering.
  - CSV output formatting and header generation.
- **Integration tests** will cover:
  - CLI execution with file-based input and output.
  - CLI execution via stdin/stdout.
  - Invalid input handling and non-zero exit codes.
  - End-to-end calculation using the included fixture.

All tests will be deterministic and will not require network access.

## Risks / Trade-offs

- **Definition of week 10** → The phrase “10th week” may be interpreted as matchweek 10, the 10th calendar week, or approximately 10 matches played per team. The chosen interpretation will be documented in the README before the fixture is finalized.
- **Historical fixture accuracy** → The implementation depends on the fixture included in `data/input/`. The fixture preparation process will be documented in the README, and the implementation will be validated against the included output.
- **Goal average vs. goal difference** → Goal average is a less intuitive tiebreaker than modern goal difference. The 1974/75 ruleset will be clearly documented, and the output will include goal difference only as an informational column.
- **Deterministic fallback** → Using team name as a final tiebreaker is a software determinism choice, not an official rule. This will be explicitly documented in the specification and README.
- **Standard library only** → Avoiding external CSV/CLI libraries keeps dependencies minimal but limits advanced formatting. The built-in `csv` module is sufficient for this use case.
- **No database** → The application is stateless and processes data in memory. This matches the non-goal of avoiding persistent storage.

## Acceptance Criteria

This change is considered complete when:

1. The OpenSpec proposal, design, specifications, and tasks exist and validate successfully.
2. `AGENTS.md` exists and contains repository-level agent instructions.
3. The application runs on Python 3.12.
4. The application reads match results from CSV input and produces a league standing table as CSV output.
5. File-based input/output and stdin/stdout execution are supported.
6. The English First Division 1974/75 ruleset ranks teams by points, goal average, and goals scored.
7. Goal difference is not used as the primary historical tiebreaker.
8. The input CSV fixture is included in the repository as a text CSV file with one match result per line.
9. The generated output CSV fixture is included in the repository as a text CSV file in the conventional league standing table format.
10. Unit tests and integration tests are included and pass.
11. The README documents setup, execution, testing, input/output formats, assumptions, limitations, and output regeneration.
12. OpenSpec validation passes for the change.
