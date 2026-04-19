"""Click CLI: promptfortress scan, promptfortress diff."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import click


@click.group()
@click.version_option(package_name="promptfortress")
def cli() -> None:
    """PromptFortress: scan and diff LLM prompts."""


@cli.command()
@click.argument("target", type=click.Path(exists=True, path_type=Path))
@click.option("--config", "-c", default="configs/default.yaml", show_default=True, help="Config file path")
@click.option("--model", default=None, help="LiteLLM-compatible model string")
@click.option("--output", "-o", default="reports", show_default=True, help="Output directory")
def scan(target: Path, config: str, model: Optional[str], output: str) -> None:
    """Scan a prompt file or directory for security issues."""
    raise NotImplementedError("scan not yet implemented")


@cli.command()
@click.argument("baseline", type=click.Path(exists=True, path_type=Path))
@click.argument("candidate", type=click.Path(exists=True, path_type=Path))
@click.option("--config", "-c", default="configs/default.yaml", show_default=True, help="Config file path")
@click.option("--output", "-o", default="reports", show_default=True, help="Output directory")
def diff(baseline: Path, candidate: Path, config: str, output: str) -> None:
    """Diff two prompt files or directories for regressions."""
    raise NotImplementedError("diff not yet implemented")
