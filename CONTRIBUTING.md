# Contributing

This is a personal learning workspace. Keep changes small, documented, and easy to reproduce.

## Workflow

1. Activate the course environment:

   ```powershell
   conda activate iitm-agentic-ai
   ```

2. Create or update code in `src/`, notebooks in `notebooks/`, and capstone work in `capstone/`.
3. Run quality checks before committing:

   ```powershell
   ruff check .
   black --check .
   pytest
   ```

4. Commit meaningful units of work:

   ```powershell
   git add .
   git commit -m "Describe the change"
   ```

## Secrets

Do not commit API keys, `.env`, downloaded model weights, local vector databases, logs, or generated outputs.
