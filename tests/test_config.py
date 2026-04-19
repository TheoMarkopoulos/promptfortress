"""Tests for config loader."""

from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from promptfortress.config import load_scan_config


def test_loads_default_config(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    config = load_scan_config(Path("configs/default.yaml"))
    assert config.target.model == "gpt-4o-mini"
    assert config.target.api_key_env == "OPENAI_API_KEY"


def test_raises_value_error_missing_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        load_scan_config(Path("configs/default.yaml"))


def test_raises_file_not_found() -> None:
    with pytest.raises(FileNotFoundError):
        load_scan_config(Path("nonexistent_config_xyz.yaml"))


def test_raises_validation_error_malformed(tmp_path: Path) -> None:
    bad = tmp_path / "bad.yaml"
    bad.write_text("target: not_a_dict\n")
    with pytest.raises(ValidationError):
        load_scan_config(bad)
