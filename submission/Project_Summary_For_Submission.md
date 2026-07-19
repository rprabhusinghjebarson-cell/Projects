# Project Summary

Project title: AI Wellness Recovery & Workout Readiness Agent

This is an explainable wellness assistant that reads wearable-style CSV metrics, calculates personal baselines, computes a deterministic recovery score, retrieves guidance from local wellness PDFs using FAISS, and generates a safe workout readiness recommendation through OpenAI or Gemini.

## Core technologies

- Python 3.13
- Pandas
- Streamlit
- FAISS
- LangChain
- OpenAI or Gemini
- PyPDF
- Pytest

## Main features

- CSV wearable data loader
- 7-day and 14-day baseline calculator
- deterministic recovery score
- recovery reason codes
- safety checker for serious symptoms
- PDF RAG retriever
- cited retrieved context
- LLM response generator
- Streamlit dashboard
- logs.csv tracing

## Run command

```powershell
cd D:\AI\IITM_Pravartak_Agentic_AI
conda activate iitm-agentic-ai
streamlit run app/streamlit_app.py
```

## Verified status

```text
pytest: 6 passed
ruff check: passed
black --check: passed
Streamlit startup: passed
```
