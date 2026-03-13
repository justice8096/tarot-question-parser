"""Keyword lists mapping words/phrases to question categories."""

from __future__ import annotations

from .models import QuestionCategory

# Keywords mapped to categories. Each keyword is checked against the lowercased question.
CATEGORY_KEYWORDS: dict[QuestionCategory, set[str]] = {
    QuestionCategory.LOVE: {
        "love", "relationship", "partner", "dating", "marriage", "romance",
        "crush", "soulmate", "twin flame", "breakup", "divorce", "ex",
        "boyfriend", "girlfriend", "husband", "wife", "spouse", "attracted",
        "chemistry", "intimacy", "commitment", "engagement", "wedding",
        "heart", "affection", "companion",
    },
    QuestionCategory.CAREER: {
        "career", "job", "work", "profession", "promotion", "boss",
        "colleague", "interview", "hired", "fired", "salary", "business",
        "entrepreneur", "startup", "resume", "occupation", "employer",
        "workplace", "office", "project", "deadline", "manager",
        "freelance", "client", "contract",
    },
    QuestionCategory.SPIRITUAL: {
        "spiritual", "soul", "purpose", "destiny", "karma", "meditation",
        "enlightenment", "awakening", "consciousness", "divine", "universe",
        "faith", "prayer", "higher self", "inner peace", "life path",
        "growth", "transformation", "meaning of life", "calling",
        "intuition", "psychic", "energy", "chakra", "aura",
    },
    QuestionCategory.HEALTH: {
        "health", "illness", "sick", "healing", "recovery", "mental health",
        "anxiety", "depression", "stress", "wellbeing", "wellness",
        "exercise", "diet", "sleep", "energy level", "fatigue",
        "therapy", "doctor", "hospital", "diagnosis", "treatment",
        "addiction", "habit", "body",
    },
    QuestionCategory.FINANCE: {
        "money", "finance", "financial", "investment", "savings", "debt",
        "loan", "mortgage", "income", "budget", "wealth", "poverty",
        "abundance", "prosperity", "stock", "crypto", "retirement",
        "tax", "expense", "profit", "loss", "bank", "credit",
    },
    QuestionCategory.DECISION: {
        "should i", "decision", "choose", "choice", "dilemma",
        "crossroads", "path", "option", "alternative", "whether",
        "torn between", "what to do", "right choice", "wrong choice",
        "pros and cons", "which way", "move forward",
    },
}

# Spread suggestions per category
CATEGORY_SPREADS: dict[QuestionCategory, list[str]] = {
    QuestionCategory.LOVE: [
        "Relationship Spread",
        "Celtic Cross",
        "Three Card",
    ],
    QuestionCategory.CAREER: [
        "Celtic Cross",
        "Past Present Future",
        "Horseshoe",
    ],
    QuestionCategory.SPIRITUAL: [
        "Celtic Cross",
        "Single Card",
        "Past Present Future",
    ],
    QuestionCategory.HEALTH: [
        "Three Card",
        "Past Present Future",
        "Single Card",
    ],
    QuestionCategory.FINANCE: [
        "Horseshoe",
        "Celtic Cross",
        "Three Card",
    ],
    QuestionCategory.DECISION: [
        "Two Paths",
        "Celtic Cross",
        "Three Card",
    ],
    QuestionCategory.GENERAL: [
        "Celtic Cross",
        "Three Card",
        "Single Card",
    ],
}
