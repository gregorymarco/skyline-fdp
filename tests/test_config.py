def test_loads_adaptation(cfg):
    assert cfg.version == "v13"
    assert cfg.fix("XNGA").sector is None
    assert cfg.fix("CIRUS").sector == "NGT-C"
    assert cfg.handoff_lead_minutes == 5
