## ADDED Requirements

### Requirement: Define English First Division 1974/75 points allocation
The English First Division 1974/75 ruleset SHALL award 2 points for a win, 1 point for a draw, and 0 points for a loss.

#### Scenario: Win awards two points
- **WHEN** a team wins a match under this ruleset
- **THEN** the team SHALL receive 2 points.

#### Scenario: Draw awards one point
- **WHEN** a team draws a match under this ruleset
- **THEN** the team SHALL receive 1 point.

#### Scenario: Loss awards zero points
- **WHEN** a team loses a match under this ruleset
- **THEN** the team SHALL receive 0 points.

### Requirement: Rank teams by historical criteria
The English First Division 1974/75 ruleset SHALL rank teams by total points, then goal average, then goals scored.

#### Scenario: Higher points rank first
- **WHEN** one team has more points than another
- **THEN** the team with more points SHALL be ranked higher regardless of goal statistics.

#### Scenario: Goal average breaks ties on points
- **WHEN** two teams are tied on points and one has a higher goal average
- **THEN** the team with the higher goal average SHALL be ranked higher.

#### Scenario: Goals scored breaks ties on goal average
- **WHEN** two teams are tied on points and goal average and one has more goals scored
- **THEN** the team with more goals scored SHALL be ranked higher.

### Requirement: Exclude modern goal difference as primary tiebreaker
The English First Division 1974/75 ruleset SHALL NOT use goal difference as the primary tiebreaker.

#### Scenario: Lower goal difference with higher goal average ranks higher
- **WHEN** a team has a lower goal difference but a higher goal average than another team tied on points
- **THEN** the team with the higher goal average SHALL be ranked higher.

### Requirement: Identify ruleset by name and description
The English First Division 1974/75 ruleset SHALL expose a name and description suitable for CLI help and documentation.

#### Scenario: Ruleset metadata
- **WHEN** the ruleset is queried for its name and description
- **THEN** it SHALL return a kebab-case identifier and a human-readable description referencing the 1974/75 season.

### Requirement: Distinguish historical rules from modern rules
The English First Division 1974/75 ruleset SHALL be documented as a historical ruleset and SHALL NOT apply modern football ranking rules such as 3 points for a win or goal difference as the primary tiebreaker.

#### Scenario: Historical rules do not use 3 points for a win
- **WHEN** a team wins a match under this ruleset
- **THEN** the team SHALL receive 2 points, not 3.

#### Scenario: Historical rules do not use goal difference as primary tiebreaker
- **WHEN** two teams are tied on points and one has a higher goal difference but a lower goal average
- **THEN** the team with the higher goal average SHALL be ranked higher.

### Requirement: Use exact goal average for ranking
The English First Division 1974/75 ruleset SHALL use the exact floating-point value of goal average for ranking, not any rounded representation used for CSV output.

#### Scenario: Teams with different exact goal averages that round to the same CSV value
- **WHEN** two teams are tied on points and their exact goal averages differ but round to the same two-decimal value in the CSV output
- **THEN** the team with the higher exact goal average SHALL be ranked higher.
