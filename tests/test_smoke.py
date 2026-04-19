"""Smoke tests — verify the package imports and CLI entrypoint loads."""

from click.testing import CliRunner

import promptfortress
from promptfortress.cli import cli


def test_version_defined() -> None:
    assert promptfortress.__version__ == "0.1.0"


def test_cli_help() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "scan" in result.output
    assert "diff" in result.output


def test_scan_subcommand_exists() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["scan", "--help"])
    assert result.exit_code == 0


def test_diff_subcommand_exists() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["diff", "--help"])
    assert result.exit_code == 0
