## ADDED Requirements

### Requirement: Represent a match result
The system SHALL provide an immutable value object representing a single football match result.

#### Scenario: Create a match result from valid data
- **WHEN** a match result is created with `date`, `home_team`, `away_team`, `home_goals`, and `away_goals`
- **THEN** it SHALL expose all fields as read-only properties.

#### Scenario: Include optional metadata
- **WHEN** a match result is created with optional metadata fields
- **THEN** it SHALL expose those metadata fields as read-only properties without affecting the core fields.

### Requirement: Enforce valid match result invariants
The match result object SHALL enforce that team names are non-empty and goal values are non-negative integers.

#### Scenario: Reject empty home team
- **WHEN** a match result is created with an empty `home_team`
- **THEN** it SHALL raise a validation error.

#### Scenario: Reject negative goals
- **WHEN** a match result is created with a negative `home_goals` or `away_goals` value
- **THEN** it SHALL raise a validation error.

### Requirement: Identify home and away outcomes
The match result object SHALL provide helpers to determine the outcome for the home and away teams.

#### Scenario: Home win outcome
- **WHEN** `home_goals` is greater than `away_goals`
- **THEN** the home team outcome SHALL be a win and the away team outcome SHALL be a loss.

#### Scenario: Draw outcome
- **WHEN** `home_goals` equals `away_goals`
- **THEN** both teams' outcomes SHALL be a draw.

#### Scenario: Away win outcome
- **WHEN** `away_goals` is greater than `home_goals`
- **THEN** the home team outcome SHALL be a loss and the away team outcome SHALL be a win.
