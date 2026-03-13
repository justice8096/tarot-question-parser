"""Question parsing implementations."""

from __future__ import annotations

from typing import Protocol

from .keywords import CATEGORY_KEYWORDS, CATEGORY_SPREADS
from .models import ParsedQuestion, QuestionCategory


class QuestionParser(Protocol):
    """Interface for question parsers."""

    def parse(self, question: str) -> ParsedQuestion: ...


class KeywordBasedParser:
    """Categorizes questions using keyword matching."""

    def parse(self, question: str) -> ParsedQuestion:
        """Parse a question and categorize it.

        Scores each category by counting keyword matches, then picks the
        highest-scoring one. Falls back to GENERAL if no keywords match.
        """
        lowered = question.lower()

        # Score each category
        scores: dict[QuestionCategory, list[str]] = {}
        for category, keywords in CATEGORY_KEYWORDS.items():
            matched = [kw for kw in keywords if kw in lowered]
            if matched:
                scores[category] = matched

        if not scores:
            return ParsedQuestion(
                original=question,
                category=QuestionCategory.GENERAL,
                confidence=0.3,
                keywords_matched=[],
                suggested_spreads=CATEGORY_SPREADS[QuestionCategory.GENERAL],
            )

        # Pick category with most keyword matches
        best_category = max(scores, key=lambda c: len(scores[c]))
        matched_keywords = scores[best_category]

        # Confidence based on match count (1 match = 0.5, 2 = 0.7, 3+ = 0.9)
        match_count = len(matched_keywords)
        if match_count >= 3:
            confidence = 0.9
        elif match_count == 2:
            confidence = 0.7
        else:
            confidence = 0.5

        return ParsedQuestion(
            original=question,
            category=best_category,
            confidence=confidence,
            keywords_matched=matched_keywords,
            suggested_spreads=CATEGORY_SPREADS[best_category],
        )
