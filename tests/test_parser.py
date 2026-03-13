"""Tests for the question parser."""

from tarot_question_parser import KeywordBasedParser, ParsedQuestion, QuestionCategory


def test_love_question() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("Will my relationship with my partner improve?")
    assert result.category == QuestionCategory.LOVE
    assert result.confidence >= 0.5
    assert len(result.keywords_matched) >= 1


def test_career_question() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("Should I take this new job offer or stay at my current workplace?")
    assert result.category == QuestionCategory.CAREER


def test_spiritual_question() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("What is my soul's purpose in this life?")
    assert result.category == QuestionCategory.SPIRITUAL


def test_finance_question() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("How can I improve my financial situation and get out of debt?")
    assert result.category == QuestionCategory.FINANCE


def test_decision_question() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("Should I move to a new city or stay where I am?")
    assert result.category == QuestionCategory.DECISION


def test_general_fallback() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("What does the future hold for me?")
    assert result.category == QuestionCategory.GENERAL
    assert result.confidence < 0.5


def test_spread_suggestions() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("Is my relationship going well?")
    assert len(result.suggested_spreads) > 0
    assert "Relationship Spread" in result.suggested_spreads


def test_high_confidence_multiple_keywords() -> None:
    parser = KeywordBasedParser()
    result = parser.parse("Will my love life improve with my soulmate partner?")
    assert result.category == QuestionCategory.LOVE
    assert result.confidence >= 0.9


def test_original_preserved() -> None:
    parser = KeywordBasedParser()
    original = "What about my career?"
    result = parser.parse(original)
    assert result.original == original
