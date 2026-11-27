import pytest

import main as m


def test_registry_counts():
    assert len(m.DIVISIONS) == 25
    assert len(m.LANES) == 5
    assert all(len(m.BY_LANE[lane]) == 5 for lane in m.LANES)


def test_key_shape_equal_across_all_25():
    shapes = {tuple(k for k in d if not k.startswith(("focus", "baseline", "keywords")))
              for d in m.DIVISIONS}
    assert shapes == {m.DIVISION_KEYS}
    assert all(all(d[k] not in (None, "", ()) for k in m.DIVISION_KEYS)
               for d in m.DIVISIONS)


def test_indexes_o1_complete():
    assert len(m.BY_ID) == len(m.BY_NAME) == len(m.BY_CODENAME) == 25
    assert m.find_division("25")["name"] == "SecretGuard-Lab"
    assert m.find_division("qsearch")["id"] == 1


@pytest.mark.parametrize("query,lane", [
    ("grover search", "quantum"),
    ("agent loop", "si-agents"),
    ("zero trust", "cybersecurity"),
    ("validator quorum", "monad-web3"),
    ("repo audit", "infra-builder"),
])
def test_router_hits_each_lane(query, lane):
    assert m.route(query)["lane"] == lane


def test_latency_sanity():
    lat = m.latency_self_test(300)
    assert lat["lookups"] == 300
    assert 0 < lat["mean_us"] < 1000
    assert lat["p95_us"] >= lat["mean_us"] * 0  # p95 reported, non-negative
    assert "zero network latency" in lat["note"]


def test_cycle_receipt_deterministic():
    a, b = m.mon_tonomous_cycle(), m.mon_tonomous_cycle()
    assert a["sha256"] == b["sha256"]
    assert a["order"] == list(range(1, 26))
    assert a["divisions_run"] == 25


@pytest.mark.parametrize("lane", list(m.LANES))
def test_each_lane_renders(lane):
    text = m.render_lane(lane)
    assert m.LANE_TITLES[lane] in text
    for d in m.BY_LANE[lane]:
        assert d["name"] in text


def test_render_divisions_lists_all_25():
    text = m.render_divisions()
    assert all(d["name"] in text for d in m.DIVISIONS)


def test_secretguard_flags_fake_fixture_and_passes_clean():
    fixture = "config line: " + "api_" + "key=FAKEVALUE123"
    assert m.secretguard_scan(fixture)["finding_count"] >= 1
    assert m.secretguard_scan("a perfectly clean readme")["clean"] is True


def test_datasynth_deterministic():
    assert m.datasynth_rows("seed", 5) == m.datasynth_rows("seed", 5)
    assert m.datasynth_rows("seed", 5) != m.datasynth_rows("other", 5)


def test_monad_figures():
    assert (m.MONAD["tps"], m.MONAD["block_ms"], m.MONAD["finality_ms"]) == (10000, 300, 600)
    assert (m.MONAD["mainnet_chain_id"], m.MONAD["testnet_chain_id"]) == (143, 10143)


def test_arena_and_promptforge_and_certpath():
    assert len(m.arena_table()) == 4
    assert m.PROMPTFORGE["total"] == 94
    progress = m.certpath_progress(["CJCA", "CDSA"])
    assert progress["percent"] == 25.0 and progress["next"] == "CPTS"
    assert "Kevin Roberts" in progress["holder_note"]


def test_workflowforge_and_quorum_and_parallel():
    assert m.workflowforge_pair("Mon-Tonomous")["tag_matches_repo"]
    assert m.validator_quorum(100)["quorum"] == 67
    assert m.parallel_speedup(0.0)["speedup"] > m.parallel_speedup(1.0)["speedup"]


# --- SIx core layer --------------------------------------------------------

def test_six_legal_walk_all_states():
    core = m.MonTonomousCore()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        core.transition(target)
    assert {h[2] for h in core.history} == set(m.SIX_TRANSITIONS)
    assert core.state == "IDLE"


def test_six_illegal_transition_raises():
    core = m.MonTonomousCore()
    with pytest.raises(m.IllegalTransitionError):
        core.transition("THINKING")


def test_six_ledger_verifies_and_tamper_fails():
    core = m.MonTonomousCore()
    outcome = core.run_cycle()
    assert outcome["ledger_verified"] and core.ledger.verify()
    core.ledger.chain[-1]["data"] = {"kind": "forged"}
    assert core.ledger.verify() is False


def test_six_gate_count_and_resting_state():
    assert len(m.HOLD_GATES) == 14
    core = m.MonTonomousCore()
    outcome = core.run_cycle()
    assert outcome["resting_state"] == "IDLE" and core.state == "IDLE"
    assert m.gate_check("exploit_execution") is not None
    assert m.gate_check("grover_search") is None


def test_six_fleet_snapshot_date_labelled():
    snap = m.SIX_FLEET_SNAPSHOT
    assert snap["snapshot_date"] == "2026-11-17"
    assert "2026-11-17" in snap["label"] and "NOT live" in snap["label"]
    assert (snap["total_images"], snap["live_images"], snap["total_pulls"]) == (40, 37, 2262)
    assert "2026-11-17" in m.render_six()


# --- Council layer: Argon DECIDER + Google Flow -----------------------------

def test_argon_tier_mapping():
    assert m.argon_tier("standard") == 2048
    assert m.argon_tier("high") == 8192
    assert m.argon_tier("final") == 32768
    assert m.ARGON_SEAT["thinking_tiers"] == [2048, 8192, 32768]
    assert m.ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
    assert m.ARGON_SEAT["live_calls"] is False
    assert m.ARGON_SEAT["can_override"] is False


def test_argon_tighten_only_never_loosens():
    assert m.tighten_verdict("HOLD", "PROCEED") == "HOLD"
    assert m.tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
    assert m.tighten_verdict("PROCEED", "CAUTION") == "CAUTION"
    assert m.tighten_verdict("PROCEED", "PROCEED") == "PROCEED"
    decision = m.argon_decide()
    assert m.VERDICT_ORDER.index(decision["verdict"]) >= \
        m.VERDICT_ORDER.index(decision["base_verdict"])
    stress = decision["stages"][2]
    assert stress["controls_passed"] is True
    assert all(a["applied"] is False for a in stress["override_attempts"])


def test_argon_trace_hash_deterministic():
    a, b = m.argon_decide(), m.argon_decide()
    assert a["trace_hash"] == b["trace_hash"]
    assert len(a["trace_hash"]) == 64
    assert a["verdict"] == b["verdict"]


def test_six_gates_force_hold_in_council():
    assert m.argon_decide(gated_actions=("exploit_execution",))["verdict"] == "HOLD"
    council = m.council_verdict(gated_actions=("autonomous_action",))
    assert council["verdict"] == "HOLD"
    assert council["gated_actions_blocked"] == ["autonomous_action"]
    # a clean council run is graded on scores alone
    clean = m.council_verdict()
    assert clean["verdict"] == clean["base_verdict"] == "CAUTION"


def test_flow_seats_four_and_plan_only():
    plan = m.flow_plan("cycle")
    assert len(m.FLOW_SEATS) == 4
    assert [s["seat_id"] for s in m.FLOW_SEATS] == [
        "flowx", "workspace-studio", "filmmaking", "datax"]
    assert plan["plan_only"] is True and plan["live_calls"] is False
    assert all(s.get("plan_only") is True for s in plan["seats"].values())
    assert plan["seats"]["workspace-studio"]["sent"] is False
    assert plan["seats"]["filmmaking"]["rendered"] is False


def test_flowx_steps_reference_real_divisions():
    plan = m.flow_plan("16")
    steps = plan["seats"]["flowx"]["steps"]
    assert len(steps) == 8
    joined = " ".join(steps)
    assert "MonadValidator-Lab" in joined
    named = [d["name"] for d in m.DIVISIONS if d["name"] in joined]
    assert len(named) >= 3


def test_council_verdict_full_picture():
    council = m.council_verdict()
    assert council["six_core"]["resting_state"] == "IDLE"
    assert council["six_core"]["ledger_verified"] is True
    assert council["six_core"]["hold_gates"] == 14
    assert council["trace_hash"] == m.argon_decide()["trace_hash"]
    assert council["flow"]["plan_only"] is True
    assert council["flow"]["seats"] == ["FlowX", "Workspace Studio",
                                         "Filmmaking", "DataX"]
    # council gates are separate from SIx's 14
    assert len(m.COUNCIL_GATES) == 2 and len(m.HOLD_GATES) == 14
    assert m.council_gate_check("flow_workspace_send") is not None
    assert m.gate_check("flow_workspace_send") is None


def test_run_checks_all_pass():
    passed, total = m.run_checks()
    assert passed == total
