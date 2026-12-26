from unittest.mock import AsyncMock

from fastapi.testclient import TestClient
import pytest

from app.main import app
from app.models.schemas import PainAnalysisRequest, SpeechLanguage, UrgencyLevel
from app.services import analyzer, speech_translation, voice_extraction
from app.services.safety_rules import safety_screen

client = TestClient(app)

BASE = {
    "body_region": "left knee", "duration_hours": 10, "pain_scale": 6,
    "pain_type": "throbbing", "symptoms": ["swelling"],
    "existing_conditions": [], "medications": [], "additional_details": "Pain after running",
}


def make_request(**overrides):
    return PainAnalysisRequest.model_validate({**BASE, **overrides})


def test_health_check():
    r = client.get("/api/v1/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"


def test_root_redirects_to_ui():
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/api/v1/"


def test_ui_is_served():
    r = client.get("/api/v1/")
    assert r.status_code == 200 and "Pain Communication System" in r.text
    assert "Pain Passport" in r.text
    assert "downloadPainPassport" in r.text
    assert 'for="body_region"' in r.text
    assert 'aria-live="polite"' in r.text
    assert 'id="highContrastSetting"' in r.text
    assert 'id="reducedMotionSetting"' in r.text
    assert 'id="speechLanguage"' in r.text
    assert 'id="speechExamples"' in r.text
    assert 'lang="hi-Latn"' in r.text
    assert "Mere haath mein dard ho raha hai." in r.text
    assert "Nanna kai novu maaduttide." in r.text
    assert "Mere hath vich dard ho reha hai." in r.text
    assert "Amar hate betha korche." in r.text
    assert "My left knee has been hurting since last night, and it is a little swollen." in r.text
    assert "updateSpeechExamples(selector.value)" in r.text
    assert "English letters" in r.text
    assert "cdn.tailwindcss.com" not in r.text
    for locale in (
        "en-IN", "hi-IN", "bn-IN", "ta-IN", "te-IN", "mr-IN",
        "kn-IN", "ml-IN", "gu-IN", "pa-IN", "ur-IN",
    ):
        assert f'value="{locale}"' in r.text
    assert "/api/v1/speech/translate" in r.text
    assert "/api/v1/voice/extract" in r.text
    assert "fill in the form" in r.text
    assert 'id="voiceAlternativesPanel"' in r.text
    assert "recognition.maxAlternatives = 3" in r.text
    assert "processSelectedVoiceTranscript" in r.text
    assert 'id="voiceReviewConfirmed"' in r.text
    assert "confirmVoiceReview()" in r.text
    assert "function getSpeechVoices(timeoutMs = 1200)" in r.text
    assert "No ${languageName} speech voice is available. The original assessment will be read aloud in English." in r.text
    assert "usingEnglishFallback ? text : translatedText" in r.text


def test_ui_stylesheet_is_served_locally():
    response = client.get("/api/v1/ui.css")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/css")
    assert ".flex" in response.text


def test_ui_uses_local_jspdf_library():
    response = client.get("/api/v1/")
    assert response.status_code == 200
    assert 'src="/api/v1/jspdf.umd.min.js"' in response.text
    assert "cdnjs.cloudflare.com/ajax/libs/jspdf" not in response.text


def test_local_jspdf_library_is_served():
    response = client.get("/api/v1/jspdf.umd.min.js")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/javascript")


@pytest.mark.parametrize(
    ("body_region", "symptoms", "details"),
    [
        ("chest", ["shortness of breath"], ""),
        ("face", ["face drooping"], ""),
        ("body", ["weakness on one side"], ""),
        ("speech", ["slurred speech"], ""),
        ("mouth", ["swelling of lips", "difficulty breathing"], ""),
        ("mouth", ["swelling of tongue", "difficulty breathing"], ""),
        ("unknown", ["heavy bleeding"], ""),
        ("unknown", [], "vomiting blood"),
        ("unknown", ["coughing blood"], ""),
        ("unknown", ["fainted"], ""),
        ("unknown", ["unconscious"], ""),
        ("unknown", [], "loss of consciousness"),
    ],
)
def test_safety_screen_flags_emergency_patterns(body_region, symptoms, details):
    level, flags = safety_screen(
        make_request(
            body_region=body_region,
            symptoms=symptoms,
            additional_details=details or None,
        )
    )

    assert level == UrgencyLevel.EMERGENCY
    assert flags


def test_safety_screen_requires_chest_and_breathing_difficulty_together():
    level, flags = safety_screen(make_request(body_region="chest"))

    assert level is None
    assert flags == []


@pytest.mark.parametrize(
    "red_flag",
    [
        "severe abdominal pain",
        "sudden severe headache",
        "new confusion",
        "seizure",
        "persistent vomiting",
        "black stool",
        "blood in stool",
        "severe shortness of breath",
    ],
)
def test_safety_screen_escalates_high_risk_terms(red_flag):
    level, flags = safety_screen(
        make_request(additional_details=f"Patient reports {red_flag}.")
    )

    assert level == UrgencyLevel.HIGH
    assert any(red_flag in flag for flag in flags)


@pytest.mark.parametrize(
    ("overrides", "expected_flag"),
    [
        ({"pain_scale": 9}, "Very severe pain"),
        ({"duration_hours": 168}, "at least one week"),
    ],
)
def test_safety_screen_flags_severe_or_persistent_pain(overrides, expected_flag):
    level, flags = safety_screen(make_request(**overrides))

    assert level == UrgencyLevel.HIGH
    assert any(expected_flag in flag for flag in flags)


def test_safety_screen_leaves_unflagged_report_unescalated():
    level, flags = safety_screen(make_request())

    assert level is None
    assert flags == []


def test_analyze_preserves_safety_flags(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "ask_openrouter_json",
        AsyncMock(
            return_value={
                "summary": "Preliminary assessment.",
                "possible_causes": ["strain", "inflammation", "other"],
                "risk_factors_noted": [],
                "urgency_level": "low",
                "suggested_actions": ["Seek prompt care."],
                "red_flags": [],
                "questions_to_monitor": [],
                "confidence_note": "Uncertain.",
                "disclaimer": "x",
            }
        ),
    )
    payload = {**BASE, "body_region":"chest", "symptoms":["shortness of breath"]}
    r = client.post("/api/v1/pain/analyze", json=payload)
    assert r.status_code == 200
    assert r.json()["urgency_level"] == "emergency"
    assert r.json()["red_flags"]


def test_triage(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "ask_openrouter_json",
        AsyncMock(
            return_value={
                "urgency_level": "low",
                "immediate_action": "Monitor and seek care if worsening.",
                "reasons": ["Reported symptoms"],
                "red_flags": [],
                "disclaimer": "x",
            }
        ),
    )
    r = client.post("/api/v1/pain/triage", json=BASE)
    assert r.status_code == 200 and "urgency_level" in r.json()


def test_triage_cannot_downgrade_emergency_safety_screen(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "ask_openrouter_json",
        AsyncMock(
            return_value={
                "urgency_level": "low",
                "immediate_action": "Monitor symptoms.",
                "reasons": ["Reported symptoms"],
                "red_flags": [],
                "disclaimer": "x",
            }
        ),
    )
    payload = {**BASE, "body_region": "chest", "symptoms": ["shortness of breath"]}

    r = client.post("/api/v1/pain/triage", json=payload)

    assert r.status_code == 200
    assert r.json()["urgency_level"] == "emergency"
    assert r.json()["red_flags"]
    assert "emergency medical care now" in r.json()["immediate_action"]


def test_speech_translation_accepts_supported_indian_language(monkeypatch):
    mock_translate = AsyncMock(return_value={"translated_text": "தமிழில் மொழிபெயர்ப்பு"})
    monkeypatch.setattr(speech_translation, "ask_openrouter_json", mock_translate)

    r = client.post(
        "/api/v1/speech/translate",
        json={"text": "Assessment results", "language": "Tamil"},
    )

    assert r.status_code == 200
    assert r.json()["translated_text"] == "தமிழில் மொழிபெயர்ப்பு"
    messages = mock_translate.await_args.args[0]
    assert "into Tamil" in messages[1]["content"]


@pytest.mark.parametrize("language", [language.value for language in SpeechLanguage])
def test_speech_translation_accepts_each_supported_language(monkeypatch, language):
    monkeypatch.setattr(
        speech_translation,
        "ask_openrouter_json",
        AsyncMock(return_value={"translated_text": "Translated assessment"}),
    )

    r = client.post(
        "/api/v1/speech/translate",
        json={"text": "Assessment results", "language": language},
    )

    assert r.status_code == 200
    assert r.json()["translated_text"] == "Translated assessment"


def test_speech_translation_rejects_unsupported_language():
    r = client.post(
        "/api/v1/speech/translate",
        json={"text": "Assessment results", "language": "French"},
    )

    assert r.status_code == 422


def test_speech_translation_rejects_blank_text():
    r = client.post(
        "/api/v1/speech/translate",
        json={"text": "   ", "language": "Hindi"},
    )

    assert r.status_code == 422


def test_voice_extraction_returns_only_structured_form_fields(monkeypatch):
    mock_extract = AsyncMock(
        return_value={
            "body_region": "left leg",
            "duration_hours": 2,
            "pain_scale": None,
            "pain_type": None,
            "symptoms": [],
            "existing_conditions": [],
            "medications": [],
            "additional_details": "मेरे पैर में दो घंटे से दर्द हो रहा है।",
        }
    )
    monkeypatch.setattr(voice_extraction, "ask_openrouter_json", mock_extract)

    r = client.post(
        "/api/v1/voice/extract",
        json={
            "transcript": "मेरे पैर में दो घंटे से दर्द हो रहा है।",
            "language": "Hindi",
        },
    )

    assert r.status_code == 200
    assert r.json()["body_region"] == "left leg"
    assert r.json()["duration_hours"] == 2
    assert r.json()["pain_scale"] is None
    assert r.json()["symptoms"] == []
    assert r.json()["additional_details"] == "मेरे पैर में दो घंटे से दर्द हो रहा है।"
    messages = mock_extract.await_args.args[0]
    assert "Speech language: Hindi" in messages[1]["content"]


def test_voice_extraction_rejects_invalid_language():
    r = client.post(
        "/api/v1/voice/extract",
        json={"transcript": "My leg hurts", "language": "French"},
    )

    assert r.status_code == 422


def test_voice_extraction_rejects_blank_transcript():
    r = client.post(
        "/api/v1/voice/extract",
        json={"transcript": " ", "language": "Hindi"},
    )

    assert r.status_code == 422
