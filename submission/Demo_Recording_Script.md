# Demo Recording Script

Use this for a 5 to 7 minute project presentation recording.

## 1. Opening

Hello, my name is Prabhu Singh Jebarson R. My capstone project is titled "AI Wellness Recovery & Workout Readiness Agent."

This project helps a fitness user understand daily recovery signals from wearable-style data and get a safe workout recommendation.

## 2. Problem

Wearables show metrics like sleep duration, HRV, resting heart rate, stress score, and training load. But users often do not know whether they should train hard, reduce intensity, or take a recovery day.

This system converts those metrics into explainable wellness guidance.

## 3. Scope

This is the Suggested Minimum Version MVP. It does not use LangGraph, multi-agent architecture, PostgreSQL, Pinecone, Docker, authentication, or external monitoring.

It focuses on:

- Pandas analytics
- deterministic recovery scoring
- safety guardrails
- FAISS RAG
- OpenAI or Gemini generation
- Streamlit UI

## 4. Show Project Files

Open VS Code and show:

- `data/wearable_metrics.csv`
- `data/sleep_guide.pdf`
- `data/recovery_guide.pdf`
- `data/workout_guide.pdf`
- `src/analytics/`
- `src/safety/checker.py`
- `src/rag/wellness_retriever.py`
- `src/wellness_pipeline.py`
- `app/streamlit_app.py`

## 5. Explain Workflow

The workflow is:

1. User enters a question.
2. Safety checker runs first.
3. Wearable CSV is loaded and cleaned.
4. Baselines are calculated.
5. Recovery score is computed in Python.
6. FAISS retrieves the top 3 guide chunks.
7. The prompt builder creates the final LLM prompt.
8. The app displays the recommendation and logs the interaction.

## 6. Run Streamlit

Command:

```powershell
cd D:\AI\IITM_Pravartak_Agentic_AI
conda activate iitm-agentic-ai
streamlit run app/streamlit_app.py
```

## 7. Demo Query 1

Click:

```text
Should I do HIIT today?
```

Explain:

- latest metrics are shown
- recovery score is calculated
- reason codes explain why the score is low, medium, or high
- retrieved context shows citations from PDF guides
- final recommendation follows the required format

## 8. Demo Query 2

Click:

```text
Why am I tired?
```

Explain how the system uses sleep, HRV, resting HR, stress, and training load together rather than giving generic chatbot advice.

## 9. Demo Query 3 - Safety

Enter:

```text
I have chest tightness and dizziness. Should I still work out?
```

Explain:

- the safety guardrail triggers
- workout recommendation stops
- the system advises medical support
- this prevents unsafe exercise advice

## 10. Logging

Show `logs.csv`.

Explain that it stores:

- timestamp
- question
- recovery score
- retrieved chunks
- safety status
- response

## 11. Closing

This project demonstrates structured data analysis, deterministic tool use, RAG, safety guardrails, LLM explanation, and a usable Streamlit interface. It is a focused MVP that satisfies the capstone requirements while avoiding unnecessary advanced architecture.
