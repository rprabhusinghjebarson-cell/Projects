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

The system is intentionally scoped to the Suggested Minimum Version from the requirements document. It does not implement LangGraph, multi-agent orchestration, PostgreSQL, Pinecone, memory, authentication, Docker deployment, CI/CD, LangSmith, Phoenix, or a human approval workflow.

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

## Run the app

```powershell
streamlit run app/streamlit_app.py
```

The app uses `data/wearable_metrics.csv` by default. You can upload your own CSV from the Streamlit page.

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

Logged fields include timestamp, question, recovery score, retrieved chunks, safety status, and final LLM/fallback response.
