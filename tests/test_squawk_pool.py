from fdp.squawk_pool import SquawkPool


def test_assign_unique():  # FDP-REQ-031
    pool = SquawkPool("4201", "4277")
    codes = [pool.assign(cs) for cs in ("TSK417", "NRL22", "TSK880")]
    assert len(set(codes)) == 3


def test_same_flight_keeps_code():  # FDP-REQ-031
    pool = SquawkPool("4201", "4277")
    assert pool.assign("TSK417") == pool.assign("TSK417")


def test_release_frees_code():  # FDP-REQ-033
    pool = SquawkPool("4201", "4277")
    code = pool.assign("TSK417")
    pool.release("TSK417")
    assert code not in pool.in_use()
