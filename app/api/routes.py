from fastapi import APIRouter
from fastapi.responses import HTMLResponse, Response
from pathlib import Path

from app.core.config import settings
from app.models.schemas import (
    HealthResponse,
    PainAnalysisRequest,
    PainAnalysisResponse,
    SpeechTranslationRequest,
    SpeechTranslationResponse,
    TriageResponse,
    VoiceExtractionRequest,
    VoiceExtractionResponse,
)
from app.services.analyzer import build_pain_analysis, build_triage_response
from app.services.speech_translation import translate_for_speech
from app.services.voice_extraction import extract_voice_fields

router = APIRouter(prefix="/api/v1", tags=["Pain Communication"])


@router.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok", service=settings.app_name, version=settings.app_version)


@router.post("/pain/analyze", response_model=PainAnalysisResponse)
async def analyze_pain(payload: PainAnalysisRequest) -> PainAnalysisResponse:
    return await build_pain_analysis(payload)


@router.post("/pain/triage", response_model=TriageResponse)
async def triage_pain(payload: PainAnalysisRequest) -> TriageResponse:
    return await build_triage_response(payload)


@router.post("/speech/translate", response_model=SpeechTranslationResponse)
async def translate_speech(payload: SpeechTranslationRequest) -> SpeechTranslationResponse:
    return await translate_for_speech(payload)


@router.post("/voice/extract", response_model=VoiceExtractionResponse)
async def extract_voice(payload: VoiceExtractionRequest) -> VoiceExtractionResponse:
    return await extract_voice_fields(payload)


@router.get("/", response_class=HTMLResponse, include_in_schema=False)
async def root() -> str:
    html = Path(__file__).resolve().parents[2] / "static" / "index.html"
    return html.read_text(encoding="utf-8")


@router.get("/ui.css", response_class=Response, include_in_schema=False)
async def ui_stylesheet() -> Response:
    css = Path(__file__).resolve().parents[2] / "static" / "ui.css"
    return Response(content=css.read_text(encoding="utf-8"), media_type="text/css")


@router.get("/jspdf.umd.min.js", response_class=Response, include_in_schema=False)
async def jspdf_library() -> Response:
    library = Path(__file__).resolve().parents[2] / "node_modules" / "jspdf" / "dist" / "jspdf.umd.min.js"
    return Response(content=library.read_text(encoding="utf-8"), media_type="application/javascript")
