from fastapi import HTTPException, status
from pydantic import ValidationError

from app.core.config import settings
from app.models.schemas import PainAnalysisRequest, PainAnalysisResponse, TriageResponse, UrgencyLevel
from app.services.openrouter_client import ask_openrouter_json
from app.services.prompt_builder import build_analysis_messages, build_triage_messages
from app.services.safety_rules import safety_screen


def _merge_safety_level(ai_level: UrgencyLevel, screened_level: UrgencyLevel | None) -> UrgencyLevel:
    rank = {UrgencyLevel.LOW: 0, UrgencyLevel.MEDIUM: 1, UrgencyLevel.HIGH: 2, UrgencyLevel.EMERGENCY: 3}
    if screened_level and rank[screened_level] > rank[ai_level]:
        return screened_level
    return ai_level


async def build_pain_analysis(request: PainAnalysisRequest) -> PainAnalysisResponse:
    screened_level, flags = safety_screen(request)
    model_output = await ask_openrouter_json(build_analysis_messages(request, flags), temperature=0.1)
    try:
        parsed = PainAnalysisResponse.model_validate(model_output)
    except ValidationError as exc:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="AI response did not match the required schema.") from exc

    parsed.urgency_level = _merge_safety_level(parsed.urgency_level, screened_level)
    parsed.red_flags = list(dict.fromkeys(flags + parsed.red_flags))
    parsed.disclaimer = settings.disclaimer
    return parsed


async def build_triage_response(request: PainAnalysisRequest) -> TriageResponse:
    screened_level, flags = safety_screen(request)
    model_output = await ask_openrouter_json(build_triage_messages(request, flags), temperature=0.05)
    try:
        parsed = TriageResponse.model_validate(model_output)
    except ValidationError as exc:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="AI response did not match the required schema.") from exc

    parsed.urgency_level = _merge_safety_level(parsed.urgency_level, screened_level)
    parsed.red_flags = list(dict.fromkeys(flags + parsed.red_flags))
    if parsed.urgency_level == UrgencyLevel.EMERGENCY and flags:
        parsed.immediate_action = "Seek emergency medical care now. Do not rely on this AI assessment to rule out a serious condition."
    parsed.disclaimer = settings.disclaimer
    return parsed
