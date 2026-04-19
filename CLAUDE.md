# PromptFortress

Scan and diff LLM prompts for security vulnerabilities and behavioral regressions.

## Commands

```bash
pip install -e ".[dev]"   # install with dev deps
npm test                  # pytest tests/
npm run lint              # ruff check src/ tests/
```

Or directly:

```bash
pytest
ruff check src/ tests/
mypy src/
```

## Conventions

- Run tools first, show result, stop — no preamble
- `src/promptfortress/` — all source modules
- `configs/` — YAML configs (never hardcode keys)
- `tests/` — pytest, no mocking internals
- `reports/` — generated output, gitignored
- Pydantic models for all data structures
- LiteLLM for all model calls
