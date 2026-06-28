# Architecture Overview

The starter architecture is intentionally modular:

```mermaid
flowchart LR
    User[User / Notebook / API] --> Agent[Agent]
    Agent --> Tools[Tools]
    Agent --> RAG[RAG Pipeline]
    RAG --> Loader[Loaders]
    RAG --> Splitter[Splitter]
    RAG --> Embeddings[Embeddings]
    RAG --> VectorDB[Vector DB]
    Agent --> LLM[LLM Provider]
    Agent --> Evaluation[Evaluation]
```

For capstone work, document decisions here:

- selected LLM provider
- retrieval strategy
- agent orchestration pattern
- memory approach
- evaluation metrics
- deployment target
