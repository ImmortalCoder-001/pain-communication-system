
# Pain Communication System

An AI-assisted pain communication prototype that helps users describe their pain symptoms and receive structured, easy-to-understand assessment information.

> **Disclaimer:** This project is an educational prototype. It is not a medical device and does not provide a medical diagnosis. It must not replace professional medical advice or emergency medical care.

## Features

- **Pain assessment form:** Enter pain details using structured fields, symptom chips, and a severity slider.
- **AI-assisted analysis:** Uses an LLM API to generate structured responses from the submitted information.
- **Emergency red-flag screening:** Runs deterministic safety checks before AI analysis and can escalate a potential emergency.
- **Structured results:** Presents urgency, red flags, monitoring questions, confidence notes, and suggested actions.
- **Pain Passport:** Displays a local timeline of previously recorded assessments and provides a copyable or downloadable clinician handoff.
- **Multilingual voice input:** Supports English (India), Hindi, Bengali, Tamil, Telugu, Marathi, Kannada, Malayalam, Gujarati, Punjabi, and Urdu, subject to browser support.
- **Translation and read-aloud:** Provides AI-assisted translation and browser speech playback.
- **Accessibility options:** Includes keyboard focus indicators, labeled inputs, screen-reader announcements, larger text, high contrast, reduced motion, and simpler instructions.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| API server (local) | Uvicorn |
| AI integration | OpenRouter API |
| AI model | Configurable through `OPENROUTER_MODEL` |
| HTTP requests | HTTPX |
| Data validation | Pydantic |
| PDF support | jsPDF |

## Project Structure

```text
pain-communication-system/
├── app/
│   └── main.py
├── static/
│   ├── index.html
│   ├── tailwind.input.css
│   └── ui.css
├── tests/
├── requirements.txt
├── package.json
├── package-lock.json
├── tailwind.config.js
├── .env.example
├── .gitignore
└── README.md
```

The structure above is illustrative. Keep the actual modules and folders from your project.

## Prerequisites

- Python 3.12 or a compatible supported version
- Node.js and npm
- Git
- An OpenRouter API key for AI-powered features

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/pain-communication-system.git
cd pain-communication-system
```

### 2. Create a Python virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install frontend dependencies and build CSS

```bash
npm ci
npm run build:css
```

If you have not changed the Tailwind input or frontend styles, you can use the already-built `static/ui.css`.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o-mini
```

Never commit `.env` or publish API keys.

### 6. Start the application

```bash
uvicorn app.main:app --reload
```

Open:

- Web application: http://127.0.0.1:8000/api/v1/
- API documentation: http://127.0.0.1:8000/docs

## Deploy on Vercel

This project uses FastAPI, which is supported by Vercel's Python runtime.

1. Push the complete project to GitHub.
2. Import the repository into Vercel.
3. Select the FastAPI framework preset if prompted.
4. Set the project root directory to the directory containing `requirements.txt` and `app/`.
5. Add the required environment variables in Vercel Project Settings:
   - `OPENROUTER_API_KEY`
   - `OPENROUTER_MODEL`
6. Deploy and test the application.

The FastAPI application must expose an instance named `app` in a Vercel-supported entry point. This project's documented local command uses `app.main:app`, so verify that `app/main.py` contains the FastAPI instance.

Do not add a custom `vercel.json` rewrite unless your actual routing setup requires one. Vercel's FastAPI framework preset can detect supported FastAPI entry points automatically.

## Environment Variables

| Variable | Purpose |
|---|---|
| `OPENROUTER_API_KEY` | Authenticates requests to OpenRouter |
| `OPENROUTER_MODEL` | Selects the model used for AI requests |

Keep secret values in local environment files or Vercel's Environment Variables settings. Do not place secrets in frontend JavaScript.

## Safety and Limitations

- AI-generated content can be inaccurate or incomplete.
- The deterministic red-flag rules are limited and cannot identify every emergency.
- Voice recognition and translation can contain errors. Users should review the transcript and assessment details.
- The Pain Passport uses limited browser-local history; it is not a validated medical record.
- Browser storage is not a secure clinical data-storage system.
- The application has not been established as a clinically validated diagnostic system.

Clinical validation, clinician review, a validated medical knowledge base, monitoring, privacy and security controls, and formal risk assessment would be necessary before real-world clinical deployment.

## Future Improvements

- Clinical review and validation of safety rules
- Secure user authentication
- Secure persistent storage, with appropriate privacy controls
- Expanded automated testing
- Improved monitoring and error handling

## Author

**Abdul Muizz**  
Information Science and Engineering  
Vemana Institute of Technology

## License

Choose and add a license before allowing others to reuse or distribute this project. If you do not want to grant reuse rights yet, do not add a license file.

