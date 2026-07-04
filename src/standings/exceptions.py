"""Domain-specific exceptions for the standings calculator."""


class StandingsError(Exception):
    """Base exception for standings calculator errors."""


class ValidationError(StandingsError):
    """Raised when input data fails validation."""


class RulesetError(StandingsError):
    """Raised when a ruleset cannot be found or used."""


class FixtureError(StandingsError):
    """Raised when a fixture file cannot be read or written."""
