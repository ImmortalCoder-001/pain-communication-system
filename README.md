# Pain Communication System — MVP v1.2

A FastAPI-based pain communication prototype with a simple browser UI, structured AI analysis, and a deterministic safety layer.

## What was upgraded (~20%)
- **User-friendly web UI:** pain form, symptom chips, severity slider, clear results and urgency badge.
- **Safer AI pipeline:** deterministic red-flag screening runs before the LLM and can prevent an AI response from downgrading urgency.
- **Better structured output:** adds red flags, monitoring questions, confidence note, and clearer action/timeframe requirements.
- **Lower model temperature:** reduces unnecessary variation in clinical-style output.
- **Input hardening:** sensible length/range validation for user-entered data.
- **Emergency handling:** if the safety layer identifies a potential emergency pattern, the API can force emergency urgency and a direct emergency-care action.
- **Tests:** health, UI, safety escalation, and triage behavior are covered.
- **Pain Passport:** turns the latest saved assessments into a per-region score timeline and a copyable or downloadable clinician handoff. The timeline is calculated locally in the browser from the same limited, on-device history; it reports what was logged and does not diagnose or predict.
- **Accessibility options:** keyboard-visible focus, labeled and described inputs, screen-reader status announcements, optional larger text, high contrast, reduced motion, and simpler instructions. Display options are saved locally in the browser.
- **Indian-language speech:** choose English (India), Hindi, Bengali, Tamil, Telugu, Marathi, Kannada, Malayalam, Gujarati, Punjabi, or Urdu for voice input. The browser can offer up to three transcript alternatives; choose the one that matches what you said before sending it to the configured AI provider to extract explicitly spoken fields. The selected transcript is retained in Additional Details. Voice-filled details require a review confirmation before analysis or triage, and editing fields after confirmation requires confirming again. Unstated fields are not intentionally filled; complete any required fields the app could not identify. Use **Translate & read aloud** to send the assessment text to the configured AI provider for translation; this uses an additional AI request, and the translated text is also shown on screen. Playback waits briefly for browser voices to load. If the selected language has no installed speech voice, the app warns the user and reads the original assessment in English, using an available English voice or the browser's default voice with English settings. Speech input and playback depend on browser and device support, and speech recognition, AI extraction, or translations can contain errors; verify all details yourself.
- **Spoken examples:** three conversational pain descriptions are shown in English letters for each supported voice language, including Hindi, Bengali, Tamil, Telugu, Marathi, Kannada, Malayalam, Gujarati, Punjabi, and Urdu. Each regional-language example includes its English meaning, and the examples change with the selected language. They are intended for speaking practice; check the transcript and form fields before submitting.
- **Local UI styles:** Tailwind utility styles are compiled into `static/ui.css` instead of loaded through the development CDN. To rebuild the stylesheet after editing the UI, run `npm install` and `npm run build:css`.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # if present, otherwise create .env manually
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/api/v1/` for the UI or `/docs` for Swagger.

Set `OPENROUTER_API_KEY` in `.env` to enable AI calls. The model remains configurable through `OPENROUTER_MODEL`.

## Deploy to Vercel

This project includes a Vercel Python function entry point and configuration. Import
the repository into Vercel and deploy it with the project root set to the repository
root. Vercel installs the Python dependencies from `requirements.txt`; the
configuration includes the UI assets and local jsPDF library in the function bundle.
The deployment root redirects to `/api/v1/`.

Add `OPENROUTER_API_KEY` as a Vercel environment variable if AI-powered analysis,
voice extraction, and translation are needed. Do not commit `.env` or paste API keys
into source files. Without the key, the UI and health endpoint remain available, but
AI-backed endpoints cannot provide their normal service.

## Important
This is an educational prototype, not a medical device or diagnostic system. The deterministic safety rules are intentionally limited and cannot detect every emergency. Real clinical validation, clinician review, a validated medical knowledge base, monitoring, privacy/security controls, and formal risk assessment would be required before real-world medical deployment.
# pain-communication-system
