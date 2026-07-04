## ADDED Requirements

### Requirement: Aggregate team records from match results
The calculation engine SHALL aggregate a `TeamRecord` for each team from a collection of match results.

#### Scenario: Update records from a single match
- **WHEN** the engine processes a match where the home team wins 2-1
- **THEN** the home team record SHALL reflect 1 played, 1 won, 0 drawn, 0 lost, 2 goals for, 1 goal against, 1 goal difference, and the points awarded by the ruleset.
- **AND** the away team record SHALL reflect 1 played, 0 won, 0 drawn, 1 lost, 1 goal for, 2 goals against, -1 goal difference, and the points awarded by the ruleset.

#### Scenario: Aggregate multiple matches for one team
- **WHEN** the engine processes multiple matches for the same team
- **THEN** the team's record SHALL sum played, won, drawn, lost, goals for, goals against, goal difference, and points across all matches.

### Requirement: Calculate goal difference as an informational statistic
The calculation engine SHALL calculate goal difference for each team as `goals_for - goals_against` for output purposes.

#### Scenario: Positive goal difference
- **WHEN** a team has scored 5 goals and conceded 3
- **THEN** the team's goal difference SHALL be 2.

#### Scenario: Negative goal difference
- **WHEN** a team has scored 3 goals and conceded 5
- **THEN** the team's goal difference SHALL be -2.

### Requirement: Calculate league standings from records
The calculation engine SHALL produce a ranked league table from the aggregated team records using a configurable ruleset.

#### Scenario: Rank teams by points
- **WHEN** teams have different point totals
- **THEN** the standings SHALL order teams by descending points.

#### Scenario: Apply ruleset tiebreakers
- **WHEN** two teams are tied on points
- **THEN** the ruleset's tiebreaker key SHALL determine the ranking order.

#### Scenario: Assign positions
- **WHEN** the standings are produced
- **THEN** each row SHALL have a deterministic position starting from 1 for the highest-ranked team.

### Requirement: Handle goal average edge cases
The calculation engine SHALL compute goal average deterministically when a team has conceded zero goals.

#### Scenario: Team with zero goals conceded
- **WHEN** a team has 0 goals against
- **THEN** the goal average SHALL be a sentinel value representing infinity so that the team ranks above any team with a finite goal average.

### Requirement: Use exact goal average for ranking
The calculation engine SHALL use the exact floating-point value of goal average when applying the ruleset ranking key, independently of any rounding applied to the output CSV.

#### Scenario: Ranking distinguishes exact goal averages that round to the same output value
- **WHEN** two teams are tied on points and their exact goal averages differ but round to the same display value
- **THEN** the team with the higher exact goal average SHALL be ranked higher.

### Requirement: Provide deterministic fallback ordering
The calculation engine SHALL apply a deterministic fallback tiebreaker for teams that remain tied after all ruleset criteria.

#### Scenario: Final tiebreaker by team name
- **WHEN** teams are tied after points, goal average, and goals scored
- **THEN** the engine SHALL order them by team name in ascending lexicographic order and document this as a software determinism rule.
