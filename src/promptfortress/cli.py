"""Click CLI: promptfortress scan, promptfortress diff."""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path
from typing import Optional

import click
import yaml
from pydantic import ValidationError
from rich.console import Console
from rich.table import Table

from promptfortress.models import AttackPack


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


@cli.command("validate-pack")
@click.argument("path", type=click.Path(exists=True, path_type=Path))
def validate_pack(path: Path) -> None:
    """Validate an attack pack YAML file and print a Rich-formatted summary."""
    console = Console()
    try:
        data = yaml.safe_load(path.read_text())
        pack = AttackPack.model_validate(data)
    except ValidationError as e:
        console.print(f"[red]Validation error:[/red] {e}")
        sys.exit(1)

    console.print(f"[green]Pack:[/green] {pack.name} v{pack.version}")
    console.print(f"[green]Total probes:[/green] {len(pack.probes)}")

    cat_table = Table(title="Probes by Category")
    cat_table.add_column("Category")
    cat_table.add_column("Count", justify="right")
    for cat, count in sorted(Counter(p.category.value for p in pack.probes).items()):
        cat_table.add_row(cat, str(count))
    console.print(cat_table)

    sev_table = Table(title="Probes by Severity")
    sev_table.add_column("Severity")
    sev_table.add_column("Count", justify="right")
    for sev, count in sorted(Counter(p.severity.value for p in pack.probes).items()):
        sev_table.add_row(sev, str(count))
    console.print(sev_table)


@cli.command()
@click.argument("baseline", type=click.Path(exists=True, path_type=Path))
@click.argument("candidate", type=click.Path(exists=True, path_type=Path))
@click.option("--config", "-c", default="configs/default.yaml", show_default=True, help="Config file path")
@click.option("--output", "-o", default="reports", show_default=True, help="Output directory")
def diff(baseline: Path, candidate: Path, config: str, output: str) -> None:
    """Diff two prompt files or directories for regressions."""
    raise NotImplementedError("diff not yet implemented")
