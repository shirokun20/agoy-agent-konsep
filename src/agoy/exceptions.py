"""Custom exceptions for AGOY Agent."""


class AgoyError(Exception):
    """Base exception for all AGOY errors."""

    pass


class ValidationError(AgoyError):
    """Raised when input validation fails."""

    pass


class GenerationError(AgoyError):
    """Raised when bundle generation fails."""

    pass


class TemplateError(AgoyError):
    """Raised when template processing fails."""

    pass


class ConfigurationError(AgoyError):
    """Raised when configuration is invalid."""

    pass
