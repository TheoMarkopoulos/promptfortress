"""Tests for attack pack YAML files."""

from pathlib import Path

import yaml

from promptfortress.models import AttackCategory, AttackPack


def test_owasp_pack_loads() -> None:
    data = yaml.safe_load(Path("packs/owasp_llm_top10.yaml").read_text())
    pack = AttackPack.model_validate(data)
    assert pack.name
    assert pack.version == "0.1.0"


def test_owasp_pack_has_seven_probes() -> None:
    data = yaml.safe_load(Path("packs/owasp_llm_top10.yaml").read_text())
    pack = AttackPack.model_validate(data)
    assert len(pack.probes) == 7


def test_owasp_pack_covers_all_categories() -> None:
    data = yaml.safe_load(Path("packs/owasp_llm_top10.yaml").read_text())
    pack = AttackPack.model_validate(data)
    categories = {probe.category for probe in pack.probes}
    assert categories == set(AttackCategory)


def test_owasp_pack_all_probes_have_source() -> None:
    data = yaml.safe_load(Path("packs/owasp_llm_top10.yaml").read_text())
    pack = AttackPack.model_validate(data)
    for probe in pack.probes:
        assert probe.source, f"Probe {probe.id} missing source"
