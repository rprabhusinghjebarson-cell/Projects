# MVP Architecture Overview

This capstone MVP uses a single, explainable workflow:

```mermaid
flowchart LR
    User[User question] --> Safety[Safety checker]
    Safety -->|Blocked| Stop[Medical-support response]
    Safety -->|Passed| CSV[Wearable CSV loader]
    CSV --> Baseline[7-day and 14-day baselines]
    Baseline --> Score[Deterministic recovery score]
    Score --> RAG[FAISS RAG over PDF guides]
    RAG --> Prompt[Prompt builder]
    Prompt --> LLM[OpenAI or Gemini]
    LLM --> UI[Streamlit recommendation]
    UI --> Logs[logs.csv]
```

## Key design choices

- Structured wearable data stays in CSV/Pandas for numeric calculations.
- PDF wellness guides are indexed locally with FAISS for retrieval.
- Recovery score is calculated in Python, not by the LLM.
- Safety symptoms stop workout planning before retrieval or generation.
- The final LLM call explains already-computed facts and retrieved guidance.

## Intentionally out of scope for this MVP

The MVP does not include advanced orchestration, database deployment, authentication, hosted deployment, or external monitoring tools.
