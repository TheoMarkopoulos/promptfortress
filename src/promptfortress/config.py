"""Config loader for PromptFortress scan configuration."""

from __future__ import annotations

import os
from pathlib import Path

import yaml

from promptfortress.models import ScanConfig


def load_scan_config(path: Path) -> ScanConfig:
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path) as f:
        data = yaml.safe_load(f)

    config = ScanConfig.model_validate(data)

    config.attack_packs = [
        str(path.parent / pack) if not Path(pack).is_absolute() else pack
        for pack in config.attack_packs
    ]

    name = config.target.api_key_env
    if not os.environ.get(name):
        raise ValueError(f"Environment variable {name} is not set")

    return config
