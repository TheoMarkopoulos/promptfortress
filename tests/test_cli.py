"""Tests for CLI commands."""

from click.testing import CliRunner

from promptfortress.cli import cli


def test_validate_pack_exits_zero() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["validate-pack", "packs/owasp_llm_top10.yaml"])
    assert result.exit_code == 0
