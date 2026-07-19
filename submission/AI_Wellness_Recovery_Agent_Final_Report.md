# AI Wellness Recovery & Workout Readiness Agent

Final Project Report - IITM Pravartak Capstone MVP

## 1. Executive Summary

The AI Wellness Recovery & Workout Readiness Agent is a local, explainable wellness assistant that converts wearable-style daily metrics into safe workout readiness guidance. It combines deterministic Python analytics, retrieval augmented generation over wellness documents, an LLM explanation layer, safety guardrails, logging, and a Streamlit interface.

This project intentionally implements the Suggested Minimum Version from the capstone requirements. It avoids advanced features that were explicitly marked unnecessary for the MVP, including LangGraph, multi-agent orchestration, PostgreSQL, Pinecone, authentication, Docker deployment, CI/CD, memory, external observability tools, and human approval workflow.

## 2. Problem Statement

Wearable devices produce many metrics such as sleep duration, resting heart rate, HRV, stress score, steps, and training load. Most users do not know how to translate these numbers into daily training decisions. The goal of this project is to answer:

"What does my wearable-style data suggest about my recovery today, and how should I adjust my workout safely?"

The assistant should not behave like a doctor. It should provide wellness guidance only, avoid diagnosis, and block workout recommendations when serious symptoms are mentioned.

## 3. Implemented MVP Scope

The implemented system includes:

- Wearable CSV loader using Pandas
- Missing-value handling, date conversion, and chronological sorting
- Latest row extraction
- 7-day and 14-day baseline calculations
- Deterministic recovery score calculation
- Recovery level classification
- Reason-code generation
- Safety checker for warning symptoms
- PDF ingestion for wellness guides
- Local FAISS vector database
- Top-3 RAG retrieval with citations
- Prompt builder that combines user question, wearable metrics, recovery score, reason codes, and retrieved guidance
- OpenAI or Gemini LLM generation
- Deterministic local fallback response when no API key is available
- Streamlit UI
- CSV logging to `logs.csv`
- Example query buttons

## 4. Architecture

The MVP uses a single Python workflow:

1. User enters a question in Streamlit.
2. Safety checker scans the user text for warning symptoms.
3. If unsafe symptoms are found, the system stops and returns a medical-support disclaimer.
4. If safe, the wearable CSV is loaded and cleaned.
5. Latest wearable metrics are extracted.
6. 7-day and 14-day baselines are calculated.
7. Recovery score and recovery level are computed deterministically.
8. The RAG retriever searches PDF wellness guides using FAISS.
9. The prompt builder combines all facts and retrieved guidance.
10. The LLM generates the final explanation and recommendation.
11. The interaction is logged to `logs.csv`.

## 5. Data Sources

### Structured Data

File: `data/wearable_metrics.csv`

Columns include:

- date
- steps
- calories_burned
- resting_heart_rate
- average_heart_rate
- max_heart_rate
- hrv
- sleep_duration_minutes
- deep_sleep_minutes
- rem_sleep_minutes
- light_sleep_minutes
- awake_minutes
- sleep_score
- stress_score
- workout_minutes
- workout_type
- workout_intensity
- training_load
- mood_score
- fatigue_score

### Unstructured Knowledge Base

Files:

- `data/sleep_guide.pdf`
- `data/recovery_guide.pdf`
- `data/workout_guide.pdf`

These PDFs provide guidance for sleep quality, recovery, workout adjustment, and exercise safety.

## 6. Deterministic Analytics

The system calculates baselines in Python rather than asking the LLM to infer numeric trends.

### Baselines

The baseline module calculates:

- 7-day average sleep
- 14-day average sleep
- 7-day average resting heart rate
- 14-day average resting heart rate
- 7-day average HRV
- 14-day average HRV
- 7-day average training load
- 14-day average training load
- 7-day average stress score
- 7-day average steps

The latest day is excluded from the historical baseline when possible, so today's values are compared against recent prior history.

### Recovery Score

The score starts at 100 and subtracts points based on:

- Sleep below baseline
- Resting heart rate above baseline
- HRV below baseline
- High stress score
- High training load
- High awake time during sleep
- Unusually high steps

Recovery levels:

- 80 to 100: High recovery
- 60 to 79: Medium recovery
- 0 to 59: Low recovery

## 7. Safety Guardrails

The safety checker blocks workout recommendations when user input includes warning symptoms such as:

- chest pain
- chest tightness
- dizziness
- fainting
- severe breathlessness
- severe injury
- unusual heart symptoms

When detected, the system does not retrieve workout guidance or ask the LLM to recommend exercise. It returns a safety-block response that advises the user not to exercise and to consult a qualified medical professional.

## 8. RAG Implementation

The RAG system reads the local PDF guides, chunks them, embeds the chunks, stores them in FAISS, and retrieves the top 3 relevant chunks.

The implementation uses a deterministic local hashing embedding model. This keeps the demo fully local and reproducible while still using a real FAISS vector index.

Retrieved chunks include citations using:

- source PDF name
- page number

## 9. LLM Usage

The LLM does not calculate recovery scores. It receives already-computed facts and is used only to produce the final user-facing explanation.

Supported providers:

- OpenAI
- Gemini

If no API key is configured, the app uses a deterministic local fallback response. This ensures the project remains demonstrable even without external API access.

## 10. Streamlit UI

The UI includes:

- page title
- LLM provider selector
- optional CSV upload
- FAISS rebuild button
- example query buttons
- question input box
- latest metrics display
- recovery score display
- recovery level display
- reason codes
- retrieved context chunks
- final recommendation
- logging notice

Example queries:

- Should I do HIIT today?
- Why am I tired?
- Explain my HRV
- Update today's workout
- High stress day

## 11. Required Output Format

Every response is structured with these headings:

- Recovery Level
- Recovery Score
- Key Signals
- Reason Codes
- Workout Recommendation
- Retrieved Guidance
- Safety Disclaimer

## 12. Logging

Each interaction is appended to `logs.csv`.

Logged fields:

- timestamp
- question
- recovery score
- recovery level
- reason codes
- retrieved chunks
- safety status
- LLM provider
- LLM model
- LLM response

This supports basic traceability without exposing hidden reasoning.

## 13. Testing and Verification

The MVP was verified locally with:

- unit tests
- linting
- Python compile check
- end-to-end pipeline run
- safety-block path run
- Streamlit startup smoke test

Final verification result:

```text
pytest: 6 passed
ruff check: passed
black --check: passed
Streamlit startup: passed
```

One non-blocking warning appears from LangChain because `langchain_community.vectorstores.FAISS` has a deprecation notice. The retriever works correctly for the MVP.

## 14. How to Run

```powershell
cd D:\AI\IITM_Pravartak_Agentic_AI
conda activate iitm-agentic-ai
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

Add API keys in `.env` if using OpenAI or Gemini. Do not commit `.env`.

## 15. Limitations

- The wearable data is synthetic sample data.
- The system is for wellness guidance, not clinical diagnosis.
- The MVP uses local FAISS rather than a hosted vector database.
- The PDF guides are compact sample guides created for the demo.
- The local hashing embedding model is reproducible and offline-friendly, but a production system could use stronger semantic embeddings.
- The MVP does not include authentication, memory, human approval workflow, production deployment, or external monitoring tools.

## 16. Future Enhancements

Possible future improvements:

- richer wearable datasets
- better semantic embeddings
- weekly trend dashboard
- charts for sleep, HRV, resting HR, and training load
- optional user preference settings
- exportable reports
- hosted deployment
- formal retrieval evaluation set

## 17. Conclusion

This capstone MVP demonstrates the core requirements of the AI Wellness Recovery & Workout Readiness Agent. It combines structured wearable analytics, deterministic recovery scoring, safety guardrails, RAG over wellness documents, LLM-based explanation, Streamlit UI, and logging into a working local application.

The project is explainable, safe, practical, and suitable for final demonstration as a focused IITM Pravartak capstone MVP.
