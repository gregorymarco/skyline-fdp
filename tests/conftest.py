from pathlib import Path

import pytest

from fdp.config import load_config

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def cfg():
    return load_config(ROOT / "config" / "sectors-v13.yaml")


@pytest.fixture
def cfg_v12():
    return load_config(ROOT / "config" / "sectors-v12.yaml")


SAMPLE_FPL = (
    "(FPL-TSK417-IS -B738/M -XNGA0640 -N0450F350 ARVOK BELTA CIRUS ELKOR FALCO GOLVA "
    "-XNGB0125 -DOF/261101)"
)
