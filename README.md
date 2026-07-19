# AI Wellness Recovery & Workout Readiness Agent

IITM Pravartak Capstone MVP.

This is a local, explainable wellness assistant that combines:

- wearable-style CSV analysis with Pandas
- deterministic recovery scoring
- safety guardrails
- FAISS-based RAG over wellness PDFs
- OpenAI or Gemini text generation
- Streamlit UI
- CSV logging

The system implements the Suggested Minimum Version from the capstone requirements. Advanced items such as LangGraph, multi-agent orchestration, PostgreSQL, Pinecone retrieval, memory, authentication, CI/CD, LangSmith, Phoenix, and human approval workflow are intentionally out of scope for the MVP. Docker support is included only as an optional local packaging/deployment path.

## Project structure

```text
app/
└── streamlit_app.py

data/
├── wearable_metrics.csv
├── recovery_guide.pdf
├── sleep_guide.pdf
└── workout_guide.pdf

src/
├── analytics/
├── rag/
├── llm/
├── safety/
└── utils/

vector_db/
requirements.txt
README.md
Dockerfile
docker-compose.yml
```

## Setup

```powershell
cd D:\AI\IITM_Pravartak_Agentic_AI
conda activate iitm-agentic-ai
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add either an OpenAI or Gemini key:

```powershell
copy .env.example .env
```

Open `.env` and set one of:

```text
OPENAI_API_KEY=...
GOOGLE_API_KEY=...
```

If no API key is available, the app still runs with a deterministic local fallback response so the MVP can be demonstrated safely.

## Run locally

```powershell
streamlit run app/streamlit_app.py
```

The app uses `data/wearable_metrics.csv` by default. You can upload your own CSV from the Streamlit page.

## Run with Docker

Build and run:

```powershell
docker build -t ai-wellness-recovery-agent .
docker run --env-file .env -p 8501:8501 ai-wellness-recovery-agent
```

Or use Docker Compose:

```powershell
docker compose up --build
```

Then open:

```text
http://localhost:8501
```

Do not put real API keys in the Docker image. Keep them in `.env` and pass them at runtime with `--env-file .env` or Docker Compose.

## Push to GitHub

```powershell
git remote add origin https://github.com/rprabhusinghjebarson-cell/Projects.git
git branch -M main
git push -u origin main
```

If the remote already exists:

```powershell
git remote set-url origin https://github.com/rprabhusinghjebarson-cell/Projects.git
git push -u origin main
```

## Run checks

```powershell
pytest
ruff check .
python -m py_compile app/streamlit_app.py
```

## Required output format

Every generated answer contains:

- Recovery Level
- Recovery Score
- Key Signals
- Reason Codes
- Workout Recommendation
- Retrieved Guidance
- Safety Disclaimer

## Safety boundary

This project is not a medical diagnosis system. It does not prescribe treatment or medication. Wearable data is treated as estimated wellness data, not clinical measurement.

If a user mentions chest pain, chest tightness, dizziness, fainting, severe breathlessness, severe injury, or similar warning symptoms, the system stops workout planning and recommends avoiding exercise and seeking qualified medical support.

## Logs

Each request is appended to:

```text
logs.csv
```

When running with Docker Compose, logs are written to:

```text
logs/logs.csv
```

Logged fields include timestamp, question, recovery score, retrieved chunks, safety status, and final LLM/fallback response.
