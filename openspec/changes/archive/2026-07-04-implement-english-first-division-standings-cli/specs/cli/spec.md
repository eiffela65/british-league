## ADDED Requirements

### Requirement: Provide a documented calculate subcommand
The CLI SHALL expose a `calculate` subcommand that reads match results, calculates standings, and writes the league table.

#### Scenario: File-based execution
- **WHEN** the user invokes `python -m standings calculate --input <path> --output <path> --ruleset <name>`
- **THEN** the CLI SHALL read the input CSV, calculate standings using the named ruleset, and write the output CSV.

#### Scenario: Stdin/stdout execution
- **WHEN** the user pipes CSV into `python -m standings calculate --ruleset <name>` and redirects stdout to a file
- **THEN** the CLI SHALL read from stdin and write the standings table to stdout.

### Requirement: Use text CSV files for input and output
The CLI SHALL accept text CSV files as input and SHALL produce a text CSV file as output. The input CSV SHALL contain one match result per line. The output CSV SHALL be a league standing table in the conventional format.

#### Scenario: Input CSV contains one game per line
- **WHEN** the parser reads a text CSV file where each non-header line contains one match result
- **THEN** the CLI SHALL process each line as an independent match result.

#### Scenario: Output CSV is a conventional league table
- **WHEN** the CLI produces the standings output
- **THEN** the output SHALL be a text CSV file with a conventional league table header and one row per team ordered by rank.

### Requirement: Provide useful help text
The CLI SHALL provide help text describing available commands, options, and rulesets.

#### Scenario: Display help for calculate command
- **WHEN** the user invokes `python -m standings calculate --help`
- **THEN** the CLI SHALL display usage information, option descriptions, and available ruleset names.

### Requirement: Return appropriate exit codes
The CLI SHALL return a zero exit code on success and a non-zero exit code on validation or runtime failures.

#### Scenario: Successful execution returns zero
- **WHEN** the CLI processes valid input and produces output successfully
- **THEN** it SHALL exit with code `0`.

#### Scenario: Validation failure returns non-zero
- **WHEN** the CLI receives invalid input, such as a row with missing required fields or negative goals
- **THEN** it SHALL exit with a non-zero code and print a clear error message to stderr.

#### Scenario: Unrecoverable runtime failure returns non-zero
- **WHEN** the CLI encounters an unrecoverable error such as a missing input file or an unsupported ruleset
- **THEN** it SHALL exit with a non-zero code and print a clear error message to stderr.

### Requirement: Delegate to domain components
The CLI SHALL not contain core domain logic; it SHALL delegate parsing, calculation, formatting, and ruleset selection to the appropriate domain modules.

#### Scenario: CLI uses domain calculator
- **WHEN** the CLI calculates standings
- **THEN** it SHALL call the calculation engine and CSV adapters rather than implementing ranking or formatting logic inline.

### Requirement: Support ruleset selection
The CLI SHALL allow the user to select a ruleset by name.

#### Scenario: Select English First Division 1974/75 ruleset
- **WHEN** the user passes `--ruleset english-first-division-1974-75`
- **THEN** the CLI SHALL use the English First Division 1974/75 ruleset for ranking.
