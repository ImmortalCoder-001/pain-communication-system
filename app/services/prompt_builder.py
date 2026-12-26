import json
from app.models.schemas import PainAnalysisRequest

SYSTEM_PROMPT = """
You are a cautious clinical-information assistant. You do NOT diagnose and you do not replace a clinician.
Your job is to organize a user's self-reported pain information, identify plausible categories of causes,
and prioritize safe next steps. Be specific about uncertainty.

Safety rules:
- Never claim certainty or say the user definitely has a condition.
- Treat red flags as higher priority than convenience or reassurance.
- Do not recommend prescription medication changes or doses.
- Do not tell a user to ignore severe or worsening symptoms.
- Distinguish common/less concerning possibilities from serious possibilities when appropriate.
- If the deterministic safety screen identifies a red flag, preserve it and do not downgrade urgency.
- Return ONLY valid JSON matching the requested schema.
""".strip()


def _payload(payload: PainAnalysisRequest) -> dict:
    return payload.model_dump(mode="json")


def build_analysis_messages(payload: PainAnalysisRequest, safety_flags: list[str] | None = None) -> list[dict[str, str]]:
    safety_flags = safety_flags or []
    user_prompt = f"""
Analyze this self-reported pain case.

Patient data:
{json.dumps(_payload(payload), ensure_ascii=False, indent=2)}

Deterministic safety-screen findings (must be respected):
{json.dumps(safety_flags, ensure_ascii=False, indent=2)}

Return exactly this JSON shape:
{{
  "summary": "2-4 sentence plain-language summary",
  "possible_causes": ["common possibility", "another possibility", "serious possibility if relevant"],
  "risk_factors_noted": ["..."],
  "urgency_level": "low|medium|high|emergency",
  "suggested_actions": ["what to do now", "when to seek care", "what to avoid"],
  "red_flags": ["specific warning signs"],
  "questions_to_monitor": ["specific changes the user should watch for"],
  "confidence_note": "brief uncertainty statement",
  "disclaimer": "brief non-diagnosis disclaimer"
}}

Quality requirements:
- Explain why the urgency level was selected through the actions and red_flags.
- Use plain language, not unexplained jargon.
- Prefer 3-5 plausible causes, ranked from more common to more concerning when possible.
- Suggested actions must include a timeframe.
- If there are no red flags, return an empty red_flags list.
- Do not invent patient facts.
""".strip()
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_prompt}]


def build_triage_messages(payload: PainAnalysisRequest, safety_flags: list[str] | None = None) -> list[dict[str, str]]:
    safety_flags = safety_flags or []
    user_prompt = f"""
Perform safety-first triage for this pain report.
Patient data:
{json.dumps(_payload(payload), ensure_ascii=False, indent=2)}
Deterministic safety-screen findings:
{json.dumps(safety_flags, ensure_ascii=False, indent=2)}

Return only:
{{
  "urgency_level": "low|medium|high|emergency",
  "immediate_action": "what to do now and timeframe",
  "reasons": ["2-5 concise reasons"],
  "red_flags": ["warning signs"],
  "disclaimer": "non-diagnosis disclaimer"
}}
Never downgrade an emergency finding from the deterministic safety screen.
""".strip()
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_prompt}]
