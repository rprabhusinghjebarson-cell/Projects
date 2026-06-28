# Capstone Project

Use this folder as your final project workspace.

## 1. Problem statement

Describe the user problem, domain, and success criteria.

## 2. Proposed solution

Explain the agentic workflow, RAG pipeline, tools, and UI/API.

## 3. Data sources

List source documents, datasets, or APIs.

## 4. Architecture

```mermaid
flowchart LR
    User[User] --> Interface[Notebook / API / App]
    Interface --> Agent[Agent Orchestrator]
    Agent --> RAG[RAG Pipeline]
    Agent --> Tools[Tools]
    RAG --> VectorDB[Vector Database]
    Agent --> LLM[LLM Provider]
    Agent --> Eval[Evaluation]
```

## 5. Evaluation

Track:

- task success rate
- answer correctness
- context groundedness
- latency
- cost
- failure modes

## 6. Folder structure

```text
capstone/
├── docs/
├── notebooks/
├── src/
├── tests/
└── README.md
```
