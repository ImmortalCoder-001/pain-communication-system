
# Pain Communication System

An AI-powered pain communication and assessment prototype designed to help users describe their pain symptoms and receive structured, easy-to-understand assessment reports.

## 🚀 Live Demo

- **Deployed API:** [Pain Communication System](https://pain-communication-syste-git-f737f3-immortalcoder-001s-projects.vercel.app/api/v1/)
- **API Documentation:** [Explore API Docs](https://pain-communication-syste-git-f737f3-immortalcoder-001s-projects.vercel.app/docs)
- **GitHub Repository:** [View Source Code](https://github.com/ImmortalCoder-001/pain-communication-system)

## 📌 About the Project

Pain Communication System is a web-based application developed to make pain communication easier through structured symptom collection and AI-assisted analysis.

Users can describe their pain, select symptoms, indicate severity, and receive a structured educational assessment report.

The system combines a Python FastAPI backend, a browser-based frontend, and Large Language Model (LLM) integration.

## ✨ Features

- **Pain Assessment Form:** Collects pain descriptions, symptoms, and severity levels.
- **AI-Powered Analysis:** Uses an LLM API to generate structured pain assessment reports.
- **Emergency Red-Flag Screening:** Implements deterministic safety checks to identify potential warning signs.
- **Urgency Classification:** Displays urgency levels based on the assessment and safety rules.
- **Multilingual Voice Input:** Supports speech input in 11 Indian languages.
- **AI-Powered Translation:** Helps process input provided in supported Indian languages.
- **Pain Passport:** Maintains a local browser-based history of previous assessments.
- **Clinician Handoff Report:** Provides a copyable and downloadable summary to help users communicate symptoms to healthcare professionals.
- **Accessibility Features:** Includes keyboard navigation, screen-reader announcements, high contrast, larger text, and reduced motion.
- **PDF Reports:** Supports report generation for sharing assessment information.

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Tailwind CSS

### Backend
- Python
- FastAPI
- Uvicorn
- Pydantic
- HTTPX

### AI Integration
- OpenRouter API
- GPT-4o-mini

### Other Tools
- Git and GitHub
- Vercel
- jsPDF

## 🏗️ Project Architecture

1. User enters pain details through the frontend.
2. The frontend sends the assessment data to the FastAPI backend.
3. The backend performs deterministic safety and red-flag checks.
4. The AI service generates a structured assessment when configured.
5. The application combines the AI response with the safety results.
6. The frontend displays the assessment report and relevant guidance.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/ImmortalCoder-001/pain-communication-system.git
```

### 2. Navigate to the Project Directory

```bash
cd pain-communication-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Frontend Dependencies

```bash
npm install
```

### 6. Build Tailwind CSS

```bash
npm run build:css
```

### 7. Configure Environment Variables

Create a `.env` file in the root directory.

```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

Never upload your actual API key to GitHub.

### 8. Run the Application Locally

```bash
uvicorn app.main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000/api/v1/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## ☁️ Deployment

The project is deployed using Vercel.

Deployment steps:

1. Push the project to GitHub.
2. Import the GitHub repository into Vercel.
3. Configure the required environment variables in Vercel Project Settings.
4. Deploy the application.
5. Verify the application and API endpoints.

**Environment Variables:**

- `OPENROUTER_API_KEY`
- `OPENROUTER_MODEL`

## 🔒 Safety and Disclaimer

This project is an educational prototype and is not a medical device or diagnostic system.

- It does not replace professional medical advice or diagnosis.
- AI-generated assessments may be inaccurate.
- Deterministic safety checks are limited and cannot identify every emergency.
- Users should seek professional medical assistance when needed.
- Clinical validation, clinician review, privacy controls, and formal risk assessment are necessary before real-world clinical use.

## 🎯 Project Objectives

- Improve communication of pain symptoms.
- Make symptom reporting more structured.
- Explore practical applications of Artificial Intelligence and LLM integration.
- Support multilingual and accessible user interaction.
- Provide organized information that users can share with healthcare professionals.

## 👨‍💻 Author

**ImmortalCoder-001**

GitHub: https://github.com/ImmortalCoder-001

## 📄 License

This project is developed for educational and academic purposes.
