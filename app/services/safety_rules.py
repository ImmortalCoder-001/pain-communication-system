"""Small deterministic safety layer that runs before the generative model."""

import re

from app.models.schemas import PainAnalysisRequest, UrgencyLevel

EMERGENCY_PATTERNS: dict[str, tuple[tuple[str, ...], ...]] = {
    "chest pain with breathing difficulty": (("chest",), ("shortness of breath",)),
    "stroke-like symptoms": (
        ("face drooping", "weakness on one side", "slurred speech", "speech difficulty"),
    ),
    "severe allergic reaction": (
        ("swelling of lips", "swelling of tongue"),
        ("difficulty breathing",),
    ),
    "major bleeding": (("heavy bleeding", "vomiting blood", "coughing blood"),),
    "loss of consciousness": (
        ("fainted", "unconscious", "loss of consciousness"),
    ),
}

HIGH_RISK_TERMS = [
    "severe abdominal pain", "sudden severe headache", "new confusion", "seizure",
    "persistent vomiting", "black stool", "blood in stool", "severe shortness of breath",
]


def safety_screen(request: PainAnalysisRequest) -> tuple[UrgencyLevel | None, list[str]]:
    text = " ".join([
        request.body_region,
        request.pain_type.value,
        *request.symptoms,
        *request.existing_conditions,
        request.additional_details or "",
    ]).lower()
    text = re.sub(r"\s+", " ", text)

    flags: list[str] = []
    for label, required_groups in EMERGENCY_PATTERNS.items():
        if all(
            any(term in text for term in alternatives)
            for alternatives in required_groups
        ):
            flags.append(f"Potential emergency pattern: {label}.")

    if flags:
        return UrgencyLevel.EMERGENCY, flags

    for term in HIGH_RISK_TERMS:
        if term in text:
            flags.append(f"Potential red flag requiring prompt clinical assessment: {term}.")

    if request.pain_scale >= 9:
        flags.append("Very severe pain (9–10/10) was reported.")
    if request.duration_hours >= 168:
        flags.append("Symptoms have been present for at least one week.")

    return (UrgencyLevel.HIGH if flags else None), flags
