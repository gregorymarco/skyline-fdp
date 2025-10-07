from fdp.conflict_alert import Track, check_pair, scan


def _t(cs, lat, lon, alt, gs, trk):
    return Track(cs, lat, lon, alt, gs, trk)


def test_head_on_same_level_alerts(cfg):  # FDP-REQ-040, FDP-REQ-041
    a = _t("A1", 45.70, -76.30, 35000, 450, 90)
    b = _t("B2", 45.70, -75.90, 35000, 430, 270)
    alert = check_pair(a, b, cfg.stca)
    assert alert is not None
    assert alert.seconds_to_conflict <= cfg.stca.lookahead_s


def test_vertically_separated_no_alert(cfg):  # FDP-REQ-041
    a = _t("A1", 45.70, -76.30, 35000, 450, 90)
    b = _t("B2", 45.70, -75.90, 37000, 430, 270)
    assert check_pair(a, b, cfg.stca) is None


def test_diverging_no_alert(cfg):  # FDP-REQ-041
    a = _t("A1", 45.70, -76.30, 35000, 450, 270)
    b = _t("B2", 45.70, -75.90, 35000, 430, 90)
    assert scan([a, b], cfg.stca) == []

