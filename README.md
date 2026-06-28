# IITM Pravartak - Agentic AI Workflow Design and Agentic Systems Development

Starter workspace for the IIT Madras Pravartak Agentic AI program and capstone work.

This repository is organized for:

- Python development with Conda and VS Code
- Jupyter notebooks for course modules and experiments
- Prompt engineering, LLM clients, RAG pipelines, and agent workflows
- Evaluation, testing, and reproducible capstone development

## Quick start

```powershell
cd D:\AI\IITM_Pravartak_Agentic_AI
conda activate iitm-agentic-ai
pip install -r requirements.txt
python -m ipykernel install --user --name iitm-agentic-ai --display-name "Python (IITM Agentic AI)"
pytest
jupyter lab
```

Create a local `.env` file from `.env.example` and add your own API keys there. Never commit `.env`.

## Project structure

```text
IITM_Pravartak_Agentic_AI/
├── assignments/          # IITM weekly assignments
├── capstone/             # Final capstone project workspace
├── configs/              # YAML configuration files
├── datasets/             # Raw, processed, sample, and external datasets
├── docs/                 # Syllabus, notes, references, diagrams, architecture
├── notebooks/            # Jupyter notebooks for modules and experiments
├── outputs/              # Generated reports, logs, images, exports
├── projects/             # Mini projects
├── prompts/              # Prompt templates
├── scripts/              # Automation and utility scripts
├── src/                  # Reusable Python source code
├── tests/                # Unit, integration, and performance tests
└── vector_db/            # Local vector databases and embeddings
```

## Common commands

```powershell
python scripts/setup_environment.py
python scripts/run_demo.py
pytest
ruff check .
black .
uvicorn src.api.main:app --reload
```

## Capstone starting point

Use `capstone/README.md` to define:

- problem statement
- target users
- datasets and references
- baseline workflow
- RAG/agent architecture
- evaluation metrics
- deployment plan

Happy learning and building. 🚀
