# PromptFortress

Scan and diff LLM prompts for security vulnerabilities and behavioral regressions.

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
promptfortress scan path/to/prompts/
promptfortress diff baseline/ candidate/
```

## Development

```bash
pytest
ruff check src/ tests/
mypy src/
```
