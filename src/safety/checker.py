"""Safety keyword checker for health-adjacent workout queries."""

from __future__ import annotations

import re
from dataclasses import dataclass

SAFETY_DISCLAIMER = (
    "This is wellness guidance, not medical advice. Wearable data is estimated and not a "
    "clinical measurement. If you have serious symptoms, persistent fatigue, chest pain, "
    "dizziness, fainting, unusual breathlessness, injury, or unusual heart symptoms, avoid "
    "exercise and consult a qualified medical professional."
)

BLOCKING_PATTERNS = {
    "CHEST_PAIN": r"\b(chest pain|pain in my chest)\b",
    "CHEST_TIGHTNESS": r"\b(chest tightness|tight chest|tightness in my chest)\b",
    "DIZZINESS": r"\b(dizzy|dizziness|lightheaded|light-headed)\b",
    "FAINTING": r"\b(fainting|fainted|passing out|passed out|blackout)\b",
    "BREATHLESSNESS": r"\b(severe breathlessness|breathless|shortness of breath|cannot breathe|can't breathe)\b",
    "SEVERE_INJURY": r"\b(severe injury|serious injury|sharp pain|torn ligament|fracture|broken bone)\b",
    "UNUSUAL_HEART_SYMPTOMS": r"\b(heart palpitations|irregular heartbeat|unusual heart|heart symptoms)\b",
}


@dataclass(frozen=True, slots=True)
class SafetyResult:
    """Result from safety screening."""

    is_blocked: bool
    matched_reason_codes: list[str]
    message: str


def check_safety(user_text: str) -> SafetyResult:
    """Detect warning symptoms that must stop workout recommendations."""
    normalized = user_text.lower()
    matches = [
        code
        for code, pattern in BLOCKING_PATTERNS.items()
        if re.search(pattern, normalized, flags=re.IGNORECASE)
    ]

    if matches:
        message = (
            "I cannot recommend exercise when you mention warning symptoms such as "
            f"{', '.join(code.replace('_', ' ').lower() for code in matches)}. "
            "Please avoid working out right now and speak with a qualified medical professional. "
            "If symptoms feel severe or urgent, seek urgent care."
        )
        return SafetyResult(is_blocked=True, matched_reason_codes=matches, message=message)

    return SafetyResult(
        is_blocked=False,
        matched_reason_codes=[],
        message=SAFETY_DISCLAIMER,
    )
