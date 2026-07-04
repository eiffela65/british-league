## ADDED Requirements

### Requirement: Parse CSV match result rows
The CSV input parser SHALL read match result rows and produce a sequence of match result objects. Each non-header line in the input CSV text file SHALL represent one match result.

#### Scenario: Parse valid CSV with required columns
- **WHEN** the parser reads a CSV row containing `date,home_team,away_team,home_goals,away_goals`
- **THEN** it SHALL produce a match result with the corresponding values.

#### Scenario: Input CSV contains one game per line
- **WHEN** the parser reads a text CSV file with a header row followed by one match result per line
- **THEN** it SHALL produce one match result object for each non-header line.

#### Scenario: Parse CSV with optional metadata columns
- **WHEN** the parser reads a CSV row containing optional columns such as `competition`, `season`, `week`, or `source`
- **THEN** it SHALL preserve the metadata without affecting the match result fields.

### Requirement: Validate required fields
The CSV input parser SHALL reject rows with missing or empty required fields.

#### Scenario: Reject missing home team
- **WHEN** the parser reads a row with an empty `home_team` value
- **THEN** it SHALL raise a validation error identifying the missing field.

#### Scenario: Reject missing away team
- **WHEN** the parser reads a row with an empty `away_team` value
- **THEN** it SHALL raise a validation error identifying the missing field.

#### Scenario: Reject missing goals
- **WHEN** the parser reads a row with empty `home_goals` or `away_goals` values
- **THEN** it SHALL raise a validation error identifying the missing field.

### Requirement: Validate goal values
The CSV input parser SHALL reject non-integer and negative goal values.

#### Scenario: Reject negative home goals
- **WHEN** the parser reads a row with a negative `home_goals` value
- **THEN** it SHALL raise a validation error indicating that goals must be non-negative.

#### Scenario: Reject negative away goals
- **WHEN** the parser reads a row with a negative `away_goals` value
- **THEN** it SHALL raise a validation error indicating that goals must be non-negative.

#### Scenario: Reject non-integer goals
- **WHEN** the parser reads a row with a non-numeric `home_goals` or `away_goals` value
- **THEN** it SHALL raise a validation error indicating that goals must be integers.

### Requirement: Normalize team names
The CSV input parser SHALL normalize leading and trailing whitespace in team names while preserving the original spelling.

#### Scenario: Trim whitespace from team names
- **WHEN** the parser reads a row with `home_team` set to `"  Liverpool  "`
- **THEN** the resulting match result SHALL store the team name as `"Liverpool"`.

#### Scenario: Preserve original spelling after trimming
- **WHEN** the parser reads a row with `away_team` set to `"  Manchester City  "`
- **THEN** the resulting match result SHALL store the team name as `"Manchester City"` with internal spacing and spelling unchanged.
