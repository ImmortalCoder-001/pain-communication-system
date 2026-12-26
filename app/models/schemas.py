from enum import Enum

from pydantic import BaseModel, Field, field_validator


class UrgencyLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    EMERGENCY = "emergency"


class PainType(str, Enum):
    SHARP = "sharp"
    DULL = "dull"
    BURNING = "burning"
    THROBBING = "throbbing"
    CRAMPING = "cramping"
    PRESSURE = "pressure"
    OTHER = "other"


class SpeechLanguage(str, Enum):
    HINDI = "Hindi"
    BENGALI = "Bengali"
    TAMIL = "Tamil"
    TELUGU = "Telugu"
    MARATHI = "Marathi"
    KANNADA = "Kannada"
    MALAYALAM = "Malayalam"
    GUJARATI = "Gujarati"
    PUNJABI = "Punjabi"
    URDU = "Urdu"


class PainAnalysisRequest(BaseModel):
    body_region: str = Field(..., min_length=2, max_length=100)
    duration_hours: float = Field(..., ge=0, le=8760)
    pain_scale: int = Field(..., ge=0, le=10)
    pain_type: PainType = Field(default=PainType.OTHER)
    symptoms: list[str] = Field(default_factory=list, max_length=20)
    existing_conditions: list[str] = Field(default_factory=list, max_length=20)
    medications: list[str] = Field(default_factory=list, max_length=30)
    additional_details: str | None = Field(default=None, max_length=1500)

    @field_validator("body_region")
    @classmethod
    def clean_body_region(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("body_region cannot be empty")
        return value


class PainAnalysisResponse(BaseModel):
    summary: str
    possible_causes: list[str]
    risk_factors_noted: list[str]
    urgency_level: UrgencyLevel
    suggested_actions: list[str]
    red_flags: list[str]
    questions_to_monitor: list[str] = Field(default_factory=list)
    confidence_note: str = "Preliminary AI-generated guidance; not a diagnosis."
    disclaimer: str


class TriageResponse(BaseModel):
    urgency_level: UrgencyLevel
    immediate_action: str
    reasons: list[str]
    red_flags: list[str] = Field(default_factory=list)
    disclaimer: str


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


class SpeechTranslationRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    language: SpeechLanguage

    @field_validator("text")
    @classmethod
    def clean_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("text cannot be empty")
        return value


class SpeechTranslationResponse(BaseModel):
    translated_text: str = Field(..., min_length=1, max_length=10000)


class VoiceExtractionRequest(BaseModel):
    transcript: str = Field(..., min_length=1, max_length=1500)
    language: SpeechLanguage

    @field_validator("transcript")
    @classmethod
    def clean_transcript(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("transcript cannot be empty")
        return value


class VoiceExtractionResponse(BaseModel):
    body_region: str | None = Field(default=None, max_length=100)
    duration_hours: float | None = Field(default=None, ge=0, le=8760)
    pain_scale: int | None = Field(default=None, ge=0, le=10)
    pain_type: PainType | None = None
    symptoms: list[str] = Field(default_factory=list, max_length=20)
    existing_conditions: list[str] = Field(default_factory=list, max_length=20)
    medications: list[str] = Field(default_factory=list, max_length=30)
    additional_details: str | None = Field(default=None, max_length=1500)
