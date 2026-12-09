"""
Domain & Application Exceptions for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)
"""

from __future__ import annotations


class DomainError(Exception):
    """Base domain error with machine-readable error code and human-readable message."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class NotFoundError(DomainError, LookupError):
    """Raised when a requested domain entity does not exist (maps to HTTP 404)."""


class BusinessRuleError(DomainError, ValueError):
    """Raised when a domain invariant or business rule is violated (maps to HTTP 400)."""
