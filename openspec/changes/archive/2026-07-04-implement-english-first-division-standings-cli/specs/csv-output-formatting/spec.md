## ADDED Requirements

### Requirement: Format standings as CSV
The CSV output formatter SHALL convert a ranked list of standings into a text CSV file representing a conventional league standing table.

#### Scenario: Produce CSV header row
- **WHEN** the formatter writes a standings table
- **THEN** the first line SHALL be the header `position,team,played,won,drawn,lost,goals_for,goals_against,goal_average,goal_difference,points`.

#### Scenario: Output is a conventional league standing table
- **WHEN** the formatter receives a ranked list of standings
- **THEN** it SHALL produce a text CSV file with the conventional league table header and one ranked team per line.

#### Scenario: Produce one data row per team
- **WHEN** the formatter receives a list of ranked standings
- **THEN** it SHALL produce one CSV row per team in ranking order.

### Requirement: Include required columns
Each CSV output row SHALL include the position, team name, matches played, won, drawn, lost, goals for, goals against, goal average, goal difference, and points.

#### Scenario: Row contains all required fields
- **WHEN** a standing row with complete statistics is formatted
- **THEN** the CSV row SHALL contain all required columns in the documented order.

### Requirement: Include goal difference as an informational column
The CSV output formatter SHALL include goal difference as an informational column while the calculation engine SHALL NOT use it as the primary ranking tiebreaker for the 1974/75 ruleset.

#### Scenario: Goal difference is present but not the ranking tiebreaker
- **WHEN** the formatter produces a standings table for the English First Division 1974/75 ruleset
- **THEN** the `goal_difference` column SHALL be present in the output
- **AND** the ranking order SHALL be determined by points, goal average, and goals scored, not by goal difference.

### Requirement: Format numeric values consistently
The CSV output formatter SHALL format numeric values consistently so that the output is deterministic and reproducible.

#### Scenario: Format goal average as a decimal
- **WHEN** a team's goal average is a finite decimal value
- **THEN** the formatter SHALL output it as a decimal string with a consistent number of fractional digits.

#### Scenario: Format infinite goal average
- **WHEN** a team has conceded zero goals and the goal average is the infinity sentinel
- **THEN** the formatter SHALL output a deterministic representation that remains sortable and readable.

### Requirement: Format goal average without affecting ranking
The CSV output formatter SHALL format goal average for display only; the ranking order SHALL be determined by the exact goal average values computed by the calculation engine and ruleset, not by the formatted values.

#### Scenario: Different exact goal averages with the same rounded display value
- **WHEN** two teams are tied on points and their exact goal averages differ but round to the same formatted value
- **THEN** the CSV formatter SHALL preserve the order determined by the exact values and SHALL NOT reorder based on the rounded display value.

### Requirement: Preserve deterministic ordering
The CSV output formatter SHALL write rows in the exact order provided by the calculation engine without re-sorting.

#### Scenario: Output order matches input standings order
- **WHEN** the formatter receives standings already ordered by rank
- **THEN** the output CSV rows SHALL appear in the same order.
