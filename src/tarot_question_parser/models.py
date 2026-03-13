"""Data models for question parsing."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class QuestionCategory(Enum):
    """Categories of tarot questions."""
    LOVE = "love"
    CAREER = "career"
    SPIRITUAL = "spiritual"
    HEALTH = "health"
    FINANCE = "finance"
    DECISION = "decision"
    GENERAL = "general"


@dataclass(frozen=True)
class ParsedQuestion:
    """Result of parsing a user's question."""
    original: str
    category: QuestionCategory
    confidence: float  # 0.0 to 1.0
    keywords_matched: list[str] = field(default_factory=list)
    suggested_spreads: list[str] = field(default_factory=list)
