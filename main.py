#!/usr/bin/env python3
"""Mon-Tonomous — 25 labs, one autonomous core.

Merges the 25 recommended repos Darion Kellar approved into ONE project,
divided evenly: 5 lanes x 5 divisions, every division with the same data
shape, the same helper pattern and exactly 2 run_checks each.

Offline, deterministic, pure Python standard library. The core is a local
in-memory registry with O(1) dict-index lookups: zero NETWORK latency by
design (no network calls, no disk I/O in lookup paths), with measured
microsecond local lookups. Nothing here calls a live vendor, chain, cloud
or model API — every division is an offline model.

Monad spine (verified figures): 10,000 TPS, 300 ms blocks, 600 ms finality,
mainnet chain id 143, testnet chain id 10143.

Council layer beside the SIx core: Gemini Argon 4 Extended Thinking as the
DECIDER seat (MAP-MODEL-STRESS-DECIDE, tighten-only, names-only, offline)
and Google Flow as a 4-seat PLAN-ONLY set (FlowX / Workspace Studio /
Filmmaking / DataX — nothing sent, rendered live or executed).
"""

import argparse
import hashlib
import os
import json
import math
import re
import statistics
import sys
import time

# --------------------------------------------------------------------------
# Monad spine — verified figures only
# --------------------------------------------------------------------------

MONAD = {
    "tps": 10000,
    "block_ms": 300,
    "finality_ms": 600,
    "mainnet_chain_id": 143,
    "testnet_chain_id": 10143,
    "consensus": "MonadBFT",
    "database": "MonadDB",
    "execution": "optimistic parallel execution",
}

LANES = ("quantum", "si-agents", "cybersecurity", "monad-web3", "infra-builder")

LANE_TITLES = {
    "quantum": "Quantum",
    "si-agents": "Synthetic Intelligence / Agents",
    "cybersecurity": "Cybersecurity",
    "monad-web3": "Monad / Web3",
    "infra-builder": "Infra / Builder Tools",
}

DIVISION_KEYS = (
    "id", "lane", "name", "codename", "purpose", "model_type",
    "inputs", "outputs", "key_metric",
)


def _div(div_id, lane, name, codename, purpose, model_type, inputs, outputs,
         key_metric, focus, baseline, keywords):
    """Build one division dict — identical key shape for all 25."""
    return {
        "id": div_id,
        "lane": lane,
        "name": name,
        "codename": codename,
        "purpose": purpose,
        "model_type": model_type,
        "inputs": tuple(inputs),
        "outputs": tuple(outputs),
        "key_metric": key_metric,
        "focus": focus,
        "baseline": baseline,
        "keywords": tuple(keywords),
    }


# --------------------------------------------------------------------------
# THE 25 DIVISIONS — 5 lanes x 5, evenly divided
# --------------------------------------------------------------------------

DIVISIONS = (
    # --- Quantum lane -----------------------------------------------------
    _div(1, "quantum", "QuantumSearch-Lab", "QSEARCH",
         "Grover search and amplitude amplification lab",
         "quantum simulation model",
         ("item count", "marked items", "seed"), ("success probability", "iterations"),
         "grover success probability", "amplitude amplification", 82,
         ("grover", "search", "amplitude", "quantum search")),
    _div(2, "quantum", "QuantumSpinLiquid-Lab", "QSPINLIQ",
         "Frustrated magnetism and quantum spin-liquid state model",
         "quantum simulation model",
         ("lattice size", "frustration", "seed"), ("entanglement estimate", "phase label"),
         "spin-liquid phase score", "frustrated spin lattice", 64,
         ("spin liquid", "spin", "frustration", "magnetism")),
    _div(3, "quantum", "FloquetEngineering-Lab", "FLOQUET",
         "Periodically driven (Floquet) quantum system engineering model",
         "quantum simulation model",
         ("drive frequency", "drive amplitude", "periods"), ("heating rate", "phase label"),
         "floquet heating rate", "periodic driving", 58,
         ("floquet", "driven", "periodic drive")),
    _div(4, "quantum", "QuantumPolaron-Lab", "QPOLARON",
         "Electron-phonon coupling and polaron formation model",
         "quantum simulation model",
         ("coupling strength", "phonon frequency", "seed"), ("binding energy", "mass shift"),
         "polaron binding energy", "electron-phonon coupling", 61,
         ("polaron", "phonon", "electron phonon")),
    _div(5, "quantum", "QuantumThermalization-Lab", "QTHERM",
         "Eigenstate thermalization and quantum chaos model",
         "quantum simulation model",
         ("system size", "disorder", "seed"), ("level spacing ratio", "thermal label"),
         "level spacing ratio", "eigenstate thermalization", 57,
         ("thermalization", "eth", "quantum chaos", "level spacing")),
    # --- SI / Agents lane -------------------------------------------------
    _div(6, "si-agents", "AgentLoop-Lab", "AGENTLOOP",
         "Plan-Observe-Execute parent + sub-agent loop and failure-point model",
         "agent architecture model",
         ("task seed", "sub-agent count"), ("step trace", "failure point list"),
         "handoff failure points", "agent loop topology", 70,
         ("agent loop", "plan observe execute", "sub-agent", "agent")),
    _div(7, "si-agents", "SIx-Arena", "SIXARENA",
         "Head-to-head benchmark of Darion's 4 synthetic intelligences",
         "benchmark model",
         ("si name", "task label"), ("arena score", "rank table"),
         "arena composite score", "synthetic intelligence benchmark", 88,
         ("arena", "six", "benchmark", "synthetic intelligence", "si")),
    _div(8, "si-agents", "PromptForge-Lab", "PROMPTFORGE",
         "Trainer for the 94 prompt codes (14 Claude + 80 Gemini) held in ACD-Quantum",
         "training model",
         ("provider", "seed"), ("practice card", "trainer score"),
         "prompt code recall", "prompt code training", 76,
         ("prompt", "promptforge", "claude codes", "gemini codes", "trainer")),
    _div(9, "si-agents", "DataSynth-Lab", "DATASYNTH",
         "Deterministic synthetic data generator with quality scoring",
         "data generation model",
         ("seed", "row count"), ("synthetic rows", "quality score"),
         "dataset quality score", "synthetic data generation", 79,
         ("datasynth", "synthetic data", "dataset", "data generation")),
    _div(10, "si-agents", "VoiceAgent-Lab", "VOICEAGENT",
         "Voice, speaker, audio and Bluetooth pipeline model",
         "media pipeline model",
         ("transcript", "speaker seed"), ("voice route", "audio plan"),
         "voice route confidence", "voice pipeline", 72,
         ("voice", "speaker", "audio", "bluetooth", "transcript")),
    # --- Cybersecurity lane ----------------------------------------------
    _div(11, "cybersecurity", "CertPath-Lab", "CERTPATH",
         "HTB certification path and cybersecurity career-layer planner",
         "career planning model",
         ("held certs", "career layers done"), ("path progress", "next step"),
         "cert path completion", "certification path", 68,
         ("certpath", "htb", "certification", "career", "cpts")),
    _div(12, "cybersecurity", "SOC-Sim-Lab", "SOCSIM",
         "SOC analyst alert triage simulator (Cortex / QRadar style)",
         "security operations model",
         ("alert seed", "alert count"), ("triage queue", "escalations"),
         "triage precision", "soc alert triage", 74,
         ("soc", "triage", "alert", "soc-sim")),
    _div(13, "cybersecurity", "PentestPath-Lab", "PENTESTPATH",
         "Authorised-testing-only pentest pipeline and attack-path model",
         "authorised testing model",
         ("scope label", "asset count"), ("attack path map", "stage plan"),
         "pipeline stage coverage", "authorised pentest pipeline", 66,
         ("pentest", "pentestpath", "attack path", "authorised testing")),
    _div(14, "cybersecurity", "ThreatIntel-Lab", "THREATINTEL",
         "Threat prioritisation and investigation model (QRadar Advisor style)",
         "threat intelligence model",
         ("indicator seed", "indicator count"), ("priority queue", "risk scores"),
         "top threat risk score", "threat prioritisation", 71,
         ("threat", "threatintel", "indicator", "prioritisation")),
    _div(15, "cybersecurity", "ZeroTrust-Lab", "ZEROTRUST",
         "Identity-first zero-trust architecture model",
         "architecture model",
         ("identity count", "policy count"), ("trust score", "gap list"),
         "zero trust posture score", "zero trust architecture", 69,
         ("zero trust", "zerotrust", "identity", "never trust")),
    # --- Monad / Web3 lane -------------------------------------------------
    _div(16, "monad-web3", "MonadValidator-Lab", "MONVALIDATOR",
         "MonadBFT validator quorum and 600 ms finality model",
         "chain consensus model",
         ("validator count", "stake seed"), ("quorum result", "finality model"),
         "quorum threshold", "monadbft quorum", 90,
         ("validator", "monad validator", "quorum", "finality", "monadbft")),
    _div(17, "monad-web3", "MonadBridge-Lab", "MONBRIDGE",
         "Cross-chain bridge risk model: lock-mint and validator-set scoring",
         "chain risk model",
         ("bridge model", "validator count"), ("risk grade", "risk score"),
         "bridge risk score", "bridge risk", 63,
         ("bridge", "monad bridge", "lock mint", "cross-chain")),
    _div(18, "monad-web3", "MEVGuard-Lab", "MEVGUARD",
         "MEV protection catalog and transaction-ordering model",
         "chain protection model",
         ("tx type", "ordering seed"), ("protection plan", "exposure score"),
         "mev exposure score", "mev protection", 67,
         ("mev", "mevguard", "front-running", "ordering")),
    _div(19, "monad-web3", "WalletGuard-Lab", "WALLETGUARD",
         "Wallet quantum-exposure grading (ECDSA / exposed public key risk)",
         "wallet risk model",
         ("account type", "key exposed"), ("risk grade", "migration note"),
         "wallet quantum risk grade", "wallet quantum exposure", 73,
         ("wallet", "walletguard", "ecdsa", "quantum exposure")),
    _div(20, "monad-web3", "ParallelExec-Lab", "PARALLELEXEC",
         "Optimistic parallel execution model: conflicts and re-runs",
         "chain execution model",
         ("tx count", "conflict ratio"), ("speedup estimate", "re-run count"),
         "parallel speedup", "optimistic parallel execution", 85,
         ("parallel", "parallelexec", "execution", "optimistic")),
    # --- Infra / Builder lane ----------------------------------------------
    _div(21, "infra-builder", "RepoAudit-Lab", "REPOAUDIT",
         "Repo sweep model: workflows, covers, Docker tags and READMEs",
         "repository audit model",
         ("repo fixtures", "expected tag"), ("audit findings", "pass rate"),
         "repo audit pass rate", "repository audit", 80,
         ("repoaudit", "repo audit", "workflows audit", "audit")),
    _div(22, "infra-builder", "DockFleet-Lab", "DOCKFLEET",
         "Docker Hub fleet registry model: images, pulls and publish status",
         "fleet registry model",
         ("image fixtures", "pull counts"), ("fleet table", "publish gaps"),
         "fleet publish coverage", "docker fleet registry", 77,
         ("dockfleet", "docker", "fleet", "docker hub")),
    _div(23, "infra-builder", "CoverForge-Lab", "COVERFORGE",
         "Cover specification generator: 2736x912 house-style covers",
         "artwork specification model",
         ("project title", "lane"), ("cover spec", "dimension check"),
         "cover spec validity", "cover generation", 75,
         ("coverforge", "cover", "cover pic", "artwork")),
    _div(24, "infra-builder", "WorkflowForge-Lab", "WORKFLOWFORGE",
         "ci.yml + docker-publish.yml pair generator with tag-vs-repo verification",
         "workflow generation model",
         ("repo name", "image name"), ("workflow pair", "tag check"),
         "workflow tag match", "workflow generation", 81,
         ("workflowforge", "workflow", "ci.yml", "docker-publish")),
    _div(25, "infra-builder", "SecretGuard-Lab", "SECRETGUARD",
         "Pre-push secret and .env scanner model over supplied text only",
         "text scanning model",
         ("supplied text",), ("findings", "clean verdict"),
         "secret findings count", "pre-push secret scanning", 84,
         ("secretguard", "secret", "env scan", "pre-push")),
)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {d["codename"].lower(): d for d in DIVISIONS}
BY_LANE = {lane: tuple(d for d in DIVISIONS if d["lane"] == lane) for lane in LANES}

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["lane"], _d["id"])
    _KEYWORD_INDEX.setdefault(LANE_TITLES[_d["lane"]].lower(), _d["id"])


def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive)."""
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_lane(lane):
    """O(1) lane lookup — always exactly 5 divisions."""
    return BY_LANE[lane]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 25 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed="mon-conomous"):
    """Deterministic per-division model: same shape and cost for all 25."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "lane": div["lane"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def lane_model(lane, seed="mon-conomous"):
    results = [division_model(d["id"], seed) for d in BY_LANE[lane]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"lane": lane, "title": LANE_TITLES[lane], "mean_score": mean,
            "divisions": results}


# --------------------------------------------------------------------------
# Division-specific facts (compact, balanced)
# --------------------------------------------------------------------------

# 07 SIx-Arena — verified facts for Darion's 4 SIs
SI_FACTS = {
    "SIx": {"modules": 45, "tests": None, "checks": None,
            "strength": "full system: Neural Core, audit ledger, HOLD gates, fleet registry"},
    "Xx0z": {"modules": None, "tests": 71, "checks": None,
             "strength": "live fan-out to OpenAI/Anthropic/Gemini/OpenRouter, 3,566 lines, 19 routes"},
    "Quantum-Synthetic-Intelligence-Cynefin-Solver": {
        "modules": None, "tests": 56, "checks": 86,
        "strength": "4 independent solvers (rule/score/kNN/quantum), quantum statevector sim"},
    "MilkyWave.SI": {"modules": None, "tests": 19, "checks": 48,
                     "strength": "planetary SI governance model, 1,109 lines, holographic OS"},
}


def arena_table():
    rows = []
    for name, facts in SI_FACTS.items():
        depth = (facts["tests"] or 0) + (facts["checks"] or 0) + (facts["modules"] or 0)
        rows.append({"si": name, "depth_points": depth, "strength": facts["strength"]})
    rows.sort(key=lambda r: (-r["depth_points"], r["si"]))
    for rank, row in enumerate(rows, 1):
        row["rank"] = rank
    return rows


# 08 PromptForge — summary counts only; the full 94-code registry lives in ACD-Quantum
PROMPTFORGE = {"claude_codes": 14, "gemini_codes": 80, "total": 94,
               "registry_home": "ACD-Quantum (Merge 9)"}


def promptforge_card(seed="learner"):
    total = PROMPTFORGE["total"]
    pick = _seed_int(f"promptforge:{seed}") % total + 1
    provider = "Claude" if pick <= PROMPTFORGE["claude_codes"] else "Gemini"
    return {"card": pick, "provider": provider, "total_codes": total,
            "registry_home": PROMPTFORGE["registry_home"]}


# 09 DataSynth — sha256-seeded deterministic synthetic rows
def datasynth_rows(seed="mon-conomous", count=5):
    rows = []
    for i in range(count):
        h = _seed_int(f"datasynth:{seed}:{i}")
        rows.append({"row": i, "value": h % 1000, "bucket": (h // 1000) % 5})
    return rows


def datasynth_quality(seed="mon-conomous", count=25):
    rows = datasynth_rows(seed, count)
    buckets = {r["bucket"] for r in rows}
    spread = len(buckets) / 5.0
    return {"rows": count, "distinct_buckets": len(buckets),
            "quality": round(0.5 + 0.5 * spread, 3)}


# 11 CertPath — HTB certs from Merge 10 source examples.
# Holder of the source example certificates: Kevin Roberts — NOT Darion.
CERTPATH = {
    "holder_note": "source example certificates held by Kevin Roberts (not Darion Kellar)",
    "certs": ("CPTS", "CWES", "CAPE", "CWEE", "COAE", "CWPE", "CDSA", "CJCA"),
    "order": ("CJCA", "CDSA", "CPTS", "CWES", "CWPE", "CAPE", "CWEE", "COAE"),
}


def certpath_progress(held=()):
    held_set = {c.upper() for c in held}
    done = [c for c in CERTPATH["order"] if c in held_set]
    nxt = next((c for c in CERTPATH["order"] if c not in held_set), None)
    return {"held": done, "held_count": len(done), "total": len(CERTPATH["order"]),
            "percent": round(100.0 * len(done) / len(CERTPATH["order"]), 1),
            "next": nxt, "holder_note": CERTPATH["holder_note"]}


# 06 AgentLoop — parent + 3 sub-agents, failure point at every handoff
AGENTLOOP_FAILURE_POINTS = (
    "parent->LLM call", "parent loop execute->plan", "parent->direct Tool",
    "fan-out to sub-agent 1", "fan-out to sub-agent 2", "fan-out to sub-agent 3",
    "sub-agent 1 loop", "sub-agent 1->LLM", "sub-agent 1->Tool",
    "sub-agent 2 loop", "sub-agent 2->LLM", "sub-agent 2->Tool",
    "sub-agent 3 loop", "sub-agent 3->LLM", "sub-agent 3->Tool",
)


def agentloop_model():
    return {"parent_loop": ("plan", "observe", "execute"), "sub_agents": 3,
            "failure_points": AGENTLOOP_FAILURE_POINTS,
            "failure_point_count": len(AGENTLOOP_FAILURE_POINTS)}


# 16 MonadValidator — quorum from verified Monad figures
def validator_quorum(n_validators):
    return {"validators": n_validators, "quorum": math.floor(2 * n_validators / 3) + 1,
            "finality_ms": MONAD["finality_ms"], "block_ms": MONAD["block_ms"]}


# 20 ParallelExec — optimistic parallel execution model
def parallel_speedup(conflict_ratio=0.25, lanes=4):
    disjoint = 1.0 - conflict_ratio
    speedup = round(1.0 + disjoint * (lanes - 1) * 0.75, 2)
    return {"conflict_ratio": conflict_ratio, "lanes": lanes, "speedup": speedup,
            "re_run_share": round(conflict_ratio * 0.5, 3)}


# 24 WorkflowForge — generated pair must carry the repo's own image tag
def workflowforge_pair(repo_name):
    image = repo_name.lower()
    ci = "name: CI\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n"
    publish = ("name: Docker Publish\non: [push]\njobs:\n  publish:\n"
               f"    tags: credkellar/{image}:latest\n")
    return {"repo": repo_name, "image": image, "ci": ci, "docker_publish": publish,
            "tag_matches_repo": f"credkellar/{image}:latest" in publish}


# 25 SecretGuard — scans SUPPLIED text only; patterns built from fragments
_SECRET_PATTERNS = (
    re.compile("api_" + r"key\s*=\s*\S+"),
    re.compile("pass" + r"word\s*=\s*\S+"),
    re.compile(r"sk-[A-Za-z0-9]{8,}"),
    re.compile(r"AKIA[0-9A-Z]{12,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"^\s*[A-Z0-9_]*(TOKEN|SECRET)\s*=\s*\S+", re.M),
)


def secretguard_scan(text):
    findings = []
    for pattern in _SECRET_PATTERNS:
        for match in pattern.finditer(text or ""):
            findings.append({"pattern": pattern.pattern[:18] + "...",
                             "match_preview": match.group(0)[:6] + "***"})
    return {"findings": findings, "finding_count": len(findings),
            "clean": len(findings) == 0,
            "scope": "supplied text only — no files, no network, no harvesting"}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 25) + 1]
        _ = BY_NAME["monadvalidator-lab"] if i % 2 else BY_LANE["quantum"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Monad spine cycle — one deterministic pass through all 25 divisions
# --------------------------------------------------------------------------

def mon_tonomous_cycle(seed="mon-conomous"):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "monad": MONAD, "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def render_divisions():
    lines = ["MON-TONOMOUS — 25 divisions, 5 lanes x 5, evenly divided", ""]
    for lane in LANES:
        lines.append(f"[{LANE_TITLES[lane]}]")
        for d in BY_LANE[lane]:
            lines.append(f"  {d['id']:02d} {d['name']:<38} {d['purpose']}")
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_lane(lane):
    model = lane_model(lane)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:02d} {r['name']:<38} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:02d} {div['name']} ({div['codename']}) — {LANE_TITLES[div['lane']]}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_arena():
    lines = ["SIx-Arena — Darion's 4 synthetic intelligences, head to head"]
    for row in arena_table():
        lines.append(f"  #{row['rank']} {row['si']}: {row['strength']}")
    return "\n".join(lines)


def render_cycle():
    cycle = mon_tonomous_cycle()
    return (f"Mon-Tonomous cycle: {cycle['divisions_run']} divisions in id order, "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


# --------------------------------------------------------------------------
# SIx CORE LAYER — sits ABOVE the 25 divisions (not a 26th division)
# Grounded in Darion's real SIx project (kimanicollier44-cmyk/SIx, local
# source ~/workspace/six/): 45 Python modules in src/, the Neural Core
# 5-state machine and its legal-transition map ported from
# src/neural_core_interface.py, the hash-chained ledger pattern from
# src/ledger_audit_logger.py, the NeuralRouter modality classification
# from src/neural_router.py, and the fleet registry snapshot from
# src/docker_fleet_registry.py (SNAPSHOT_DATE 2026-11-17).
# The 14 HOLD gate NAMES are modelled generically (labelled as modelled):
# the local SIx source fixes the gate count pattern, not a name list.
# --------------------------------------------------------------------------

SIX_FACTS = {
    "project": "SIx (kimanicollier44-cmyk/SIx)",
    "modules_in_src": 45,
    "module_groups": ("router", "classifier", "audit", "fleet", "neural core"),
    "sample_modules": (
        "neural_router.py", "app_gateway.py", "neural_core_interface.py",
        "ledger_audit_logger.py", "docker_fleet_registry.py",
        "adversarial_defense.py", "consensus_validator.py",
        "multi_agent_negotiation.py", "mesh_orchestrator.py",
        "pq_crypto_bridge.py", "quantum_neural_cryptography.py",
        "honeypot_mission_guard.py",
    ),
    "router": {
        "modalities": ("text", "vision", "audio", "sensor", "multimodal"),
        "routes": ("safety_blocked", "neuromorphic_fast", "local_slm", "frontier"),
        "rule": "classify by modality; safety-guard block first; sensor or "
                "low-latency -> neuromorphic_fast; else local SLM or frontier "
                "by complexity",
    },
}

# Fleet registry — DATED SNAPSHOT 2026-11-17, never live counts.
SIX_FLEET_SNAPSHOT = {
    "snapshot_date": "2026-11-17",
    "label": "snapshot dated 2026-11-17 — frozen counts, NOT live",
    "total_images": 40,
    "live_images": 37,
    "pending_images": 3,
    "total_pulls": 2262,
}

# Legal transitions — ported verbatim from SIx TRANSITIONS.
SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

# Per-state params — ported from SIx _STATE_PARAMS (behaviour descriptors).
SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 25-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


class MonTonomousCore:
    """SIx Neural Core pattern driving Mon-Tonomous.

    Starts IDLE; history uses logical ticks — never wall clock.
    route() walks LISTENING->THINKING->RESPONDING->IDLE;
    cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed="mon-conomous"):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = mon_tonomous_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Mon-Tonomous SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


# SIx's 14 HOLD gates as Mon-Tonomous's gate layer.
# Count grounded in SIx; gate NAMES modelled generically (labelled modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_vendor_api_call",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    fleet = SIX_FLEET_SNAPSHOT
    lines = [
        "SIx CORE — the core layer above Mon-Tonomous's 25 divisions",
        f"Source: {SIX_FACTS['project']} — {SIX_FACTS['modules_in_src']} modules "
        f"({', '.join(SIX_FACTS['module_groups'])})",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route() runs LISTENING->THINKING->RESPONDING; cycle() runs THINKING,",
        "  LEARNING appends the cycle receipt to the hash-chained audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        "Router: classify by modality "
        f"({'/'.join(SIX_FACTS['router']['modalities'])}) -> "
        f"{'/'.join(SIX_FACTS['router']['routes'])}",
        f"Fleet registry ({fleet['label']}): {fleet['total_images']} images, "
        f"{fleet['live_images']} LIVE, {fleet['total_pulls']} pulls, "
        f"{fleet['pending_images']} pending",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — sits beside the SIx core, above the Monad spine and the
# 25 divisions. Two seats, both names-only and offline:
#   1. Gemini Argon 4 Extended Thinking — the DECIDER seat (Darion's
#      "Gemini Pro Thinking Extended" seat, same pattern as ACD-Quantum):
#      MAP -> MODEL -> STRESS -> DECIDE, thinking tiers 2048/8192/32768,
#      TIGHTEN-ONLY (may only move a verdict PROCEED -> CAUTION -> HOLD,
#      never loosen one, never override an SIx HOLD gate), sha256 trace.
#      NO live Gemini API call — a deterministic decision model over
#      local cycle data; the key name is presence-checked only.
#   2. Google Flow — the PLAN-ONLY seat set: FlowX, Workspace Studio,
#      Filmmaking, DataX. Every output is a plan; nothing is sent,
#      rendered live or executed (live calls gated by COUNCIL_GATES,
#      which are Mon-Tonomous council gates — distinct from SIx's 14).
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    return bool(os.environ.get("GEMINI" + "_API_KEY"))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(), seed="mon-conomous"):
    """Offline deterministic DECIDER over a Mon-Tonomous cycle result.

    MAP inventories the cycle, MODEL grades a base verdict from the mean
    score, STRESS runs negative controls (a loosen attempt and a score-
    raise attempt, both rejected) plus a weakness probe, DECIDE emits a
    verdict that is never more permissive than the base — and any action
    blocked by an SIx HOLD gate forces HOLD outright.
    """
    if cycle is None:
        cycle = mon_tonomous_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    lane_means = {lane: lane_model(lane, seed)["mean_score"] for lane in LANES}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "mean_score": cycle["mean_score"],
                 "lane_means": lane_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 5 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


# Google Flow — 4 plan-only seats. plan_only is carried in every seat dict
# and in the plan as a whole; drafts are UNSENT, shots are unrendered,
# nothing is executed.
FLOW_SEATS = (
    {"seat_id": "flowx", "name": "FlowX", "role": "PLAN-ONLY",
     "kind": "multi-step flow graph"},
    {"seat_id": "workspace-studio", "name": "Workspace Studio", "role": "PLAN-ONLY",
     "kind": "draft documents (UNSENT)"},
    {"seat_id": "filmmaking", "name": "Filmmaking", "role": "PLAN-ONLY",
     "kind": "storyboard plan"},
    {"seat_id": "datax", "name": "DataX", "role": "PLAN-ONLY",
     "kind": "data plan"},
)

# Mon-Tonomous COUNCIL gates — separate from SIx's 14 HOLD gates.
COUNCIL_GATES = tuple(
    {"name": name, "effect": "blocks the named live Flow action; plans stay allowed",
     "origin": "Mon-Tonomous council gate (NOT an SIx gate)"}
    for name in ("live_flow_call", "flow_workspace_send")
)


def council_gate_check(action):
    """Return the council gate blocking an action, or None if not gated."""
    for gate in COUNCIL_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def _flow_topic_division(topic):
    if str(topic).strip().lower() in ("cycle", "all", ""):
        return None
    return find_division(topic) or route(topic)


def flow_plan(topic="cycle"):
    """Deterministic PLAN-ONLY Flow plan for a division or the full cycle.

    FlowX steps name real Mon-Tonomous modes and real division names;
    the Workspace Studio draft is UNSENT; the Filmmaking storyboard is a
    5-shot plan; DataX plans the topic's data outputs. Nothing is sent,
    rendered live or executed.
    """
    div = _flow_topic_division(topic)
    label = div["name"] if div else "Mon-Tonomous 25-division cycle"
    names = [d["name"] for d in DIVISIONS]
    focus_names = [div["name"]] + [n for n in names if n != (div and div["name"])][:2] \
        if div else names[:3]
    steps = [
        f"Route the request with the O(1) router (route mode) to {focus_names[0]}",
        f"Score {focus_names[0]} with the generic division engine (division mode)",
        f"Run the full pass (cycle mode) so {focus_names[1]} and "
        f"{focus_names[2]} are scored in the same receipt",
        "Walk the SIx core LISTENING -> THINKING -> RESPONDING (six mode)",
        "Let the Argon DECIDER grade the cycle (council mode)",
        "Append the cycle receipt to the hash-chained audit ledger",
        f"Draft the {label} summary in Workspace Studio (UNSENT)",
        "Close with the DataX export plan — no live call, no send",
    ]
    flowx = {"seat": FLOW_SEATS[0]["name"], "seat_id": "flowx",
             "plan_only": True, "live_calls": False, "steps": steps,
             "step_count": len(steps)}
    workspace = {"seat": FLOW_SEATS[1]["name"], "seat_id": "workspace-studio",
                 "plan_only": True, "sent": False,
                 "drafts": [f"{label} — council summary (draft, UNSENT)",
                            f"{label} — division score table (draft, UNSENT)"]}
    shots = [f"Wide shot: the 5 lanes light up, {focus_names[0]} highlighted",
             f"Close-up: {focus_names[0]}'s key metric ticks upward",
             "The SIx Neural Core pulses THINKING over the Monad spine",
             "The Argon DECIDER stamp lands: verdict + trace hash",
             f"Pull-back: all 25 divisions under one receipt for {label}"]
    filmmaking = {"seat": FLOW_SEATS[2]["name"], "seat_id": "filmmaking",
                  "plan_only": True, "rendered": False, "shots": shots,
                  "shot_count": len(shots)}
    datax = {"seat": FLOW_SEATS[3]["name"], "seat_id": "datax",
             "plan_only": True, "executed": False,
             "plan": [f"Collect division scores for {label}",
                      "Join lane means from the MAP stage",
                      "Attach cycle sha256 + Argon trace hash",
                      "Export plan only — no live DataX call"]}
    return {"topic": label, "division_id": div["id"] if div else None,
            "plan_only": True, "live_calls": False,
            "seats": {"flowx": flowx, "workspace-studio": workspace,
                      "filmmaking": filmmaking, "datax": datax}}


def council_verdict(seed="mon-conomous", stakes="final", gated_actions=()):
    """The full council picture for one cycle: SIx core + Argon + Flow.

    Runs the cycle through a fresh MonTonomousCore (receipt lands in the
    hash-chained ledger), lets the Argon DECIDER grade it (tighten-only;
    SIx-gated actions force HOLD), and attaches a PLAN-ONLY Flow plan.
    """
    core = MonTonomousCore()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    plan = flow_plan("cycle")
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "argon": decision,
            "flow": {"plan_only": plan["plan_only"],
                     "seats": [s["name"] for s in FLOW_SEATS],
                     "live_calls": plan["live_calls"]},
            "council_gates": [g["name"] for g in COUNCIL_GATES]}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_flow(topic="cycle"):
    plan = flow_plan(topic)
    lines = [f"GOOGLE FLOW — PLAN-ONLY plan for {plan['topic']}",
             "Nothing is sent, rendered live or executed."]
    flowx = plan["seats"]["flowx"]
    lines.append(f"[FlowX] {flowx['step_count']}-step graph:")
    for i, step in enumerate(flowx["steps"], 1):
        lines.append(f"  {i}. {step}")
    ws = plan["seats"]["workspace-studio"]
    lines.append(f"[Workspace Studio] drafts (UNSENT): {'; '.join(ws['drafts'])}")
    film = plan["seats"]["filmmaking"]
    lines.append(f"[Filmmaking] {film['shot_count']}-shot storyboard plan:")
    for i, shot in enumerate(film["shots"], 1):
        lines.append(f"  {i}. {shot}")
    datax = plan["seats"]["datax"]
    lines.append(f"[DataX] data plan: {'; '.join(datax['plan'])}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["MON-TONOMOUS COUNCIL — SIx core + Argon DECIDER + Google Flow",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}",
             f"Google Flow: plan-only, seats: {', '.join(council['flow']['seats'])}",
             f"Council gates (separate from SIx's 14): "
             f"{', '.join(council['council_gates'])}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (50) + core checks
# --------------------------------------------------------------------------

def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core checks
    check("registry has exactly 25 divisions", len(DIVISIONS) == 25)
    check("exactly 5 lanes", len(LANES) == 5)
    check("every lane has exactly 5 divisions",
          all(len(BY_LANE[lane]) == 5 for lane in LANES))
    check("all divisions share identical public keys",
          all(tuple(k for k in d if not k.startswith(("focus", "baseline", "keywords")))
              == DIVISION_KEYS for d in DIVISIONS))
    check("ids are 1..25 in order", [d["id"] for d in DIVISIONS] == list(range(1, 26)))
    check("O(1) indexes complete",
          len(BY_ID) == 25 and len(BY_NAME) == 25 and len(BY_CODENAME) == 25)
    check("router hits quantum lane", (route("grover search") or {}).get("lane") == "quantum")
    check("router hits si-agents lane", (route("agent loop") or {}).get("lane") == "si-agents")
    check("router hits cybersecurity lane", (route("zero trust") or {}).get("lane") == "cybersecurity")
    check("router hits monad-web3 lane", (route("validator quorum") or {}).get("lane") == "monad-web3")
    check("router hits infra-builder lane", (route("repo audit") or {}).get("lane") == "infra-builder")
    lat = latency_self_test(500)
    check("latency mean lookup < 1ms (1000us)", lat["mean_us"] < 1000)
    cyc1, cyc2 = mon_tonomous_cycle(), mon_tonomous_cycle()
    check("cycle receipt deterministic", cyc1["sha256"] == cyc2["sha256"])
    check("cycle runs all 25 in id order", cyc1["order"] == list(range(1, 26)))
    check("monad figures verified",
          MONAD["tps"] == 10000 and MONAD["block_ms"] == 300
          and MONAD["finality_ms"] == 600 and MONAD["mainnet_chain_id"] == 143
          and MONAD["testnet_chain_id"] == 10143)
    check("arena covers exactly 4 SIs", len(arena_table()) == 4)
    check("promptforge totals 14 + 80 = 94",
          PROMPTFORGE["claude_codes"] + PROMPTFORGE["gemini_codes"] == PROMPTFORGE["total"] == 94)
    check("certpath has 8 HTB certs, holder is not Darion",
          len(CERTPATH["certs"]) == 8 and "Kevin Roberts" in CERTPATH["holder_note"])
    check("agentloop has 3 sub-agents and 15 failure points",
          agentloop_model()["sub_agents"] == 3 and agentloop_model()["failure_point_count"] == 15)
    dirty = "api_" + "key=FAKEVALUE123 in a fixture"
    check("secretguard flags a fake key fixture", secretguard_scan(dirty)["finding_count"] >= 1)
    check("secretguard passes clean text", secretguard_scan("a perfectly clean readme")["clean"])
    check("datasynth deterministic", datasynth_rows("s", 5) == datasynth_rows("s", 5))
    check("workflowforge tag matches repo",
          workflowforge_pair("Mon-Tonomous")["tag_matches_repo"])
    check("validator quorum is 2/3 + 1", validator_quorum(100)["quorum"] == 67)
    # SIx core checks (core layer — outside the 50 even division checks)
    walk = MonTonomousCore()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        walk.transition(target)
    check("six legal walk visits all 5 states",
          {h[2] for h in walk.history} == set(SIX_TRANSITIONS) and walk.state == "IDLE")
    illegal = MonTonomousCore()
    try:
        illegal.transition("THINKING")
        illegal_ok = False
    except IllegalTransitionError:
        illegal_ok = True
    check("six illegal transition raises", illegal_ok)
    core = MonTonomousCore()
    outcome = core.run_cycle()
    check("six cycle writes receipt to ledger and verifies",
          outcome["ledger_verified"] and core.ledger.verify()
          and core.ledger.chain[-1]["data"]["sha256"] == outcome["cycle"]["sha256"])
    tampered = MonTonomousCore()
    tampered.run_cycle()
    tampered.ledger.chain[-1]["data"] = {"kind": "forged"}
    check("six tampered ledger entry fails verification", not tampered.ledger.verify())
    check("six gate count == 14", len(HOLD_GATES) == 14)
    check("six core rests at IDLE after a full cycle",
          outcome["resting_state"] == "IDLE" and core.state == "IDLE")
    check("six fleet snapshot is date-labelled 2026-11-17",
          SIX_FLEET_SNAPSHOT["snapshot_date"] == "2026-11-17"
          and "2026-11-17" in SIX_FLEET_SNAPSHOT["label"])
    check("six route_query walks core and finds a division",
          MonTonomousCore().route_query("grover search")["id"] == 1)
    # Council checks (council layer — outside the 50 division checks and
    # outside the SIx core checks; SIx gate count stays 14 throughout)
    check("council argon tiers standard/high/final = 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    check("council argon seat names-only, offline, can_override False",
          ARGON_SEAT["live_calls"] is False and ARGON_SEAT["can_override"] is False
          and ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"])
    check("council tighten-only: HOLD can never be loosened",
          tighten_verdict("HOLD", "PROCEED") == "HOLD"
          and tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
          and tighten_verdict("PROCEED", "HOLD") == "HOLD"
          and tighten_verdict("PROCEED", "CAUTION") == "CAUTION")
    dec1, dec2 = argon_decide(), argon_decide()
    check("council argon stress controls pass (loosen + raise rejected)",
          dec1["stages"][2]["controls_passed"] is True)
    check("council argon trace hash deterministic",
          dec1["trace_hash"] == dec2["trace_hash"] and len(dec1["trace_hash"]) == 64)
    check("council SIx gate forces HOLD regardless of scores",
          argon_decide(gated_actions=("exploit_execution",))["verdict"] == "HOLD"
          and council_verdict(gated_actions=("autonomous_action",))["verdict"] == "HOLD")
    plan = flow_plan("16")
    check("council flow seats == 4 and every seat plan_only",
          len(FLOW_SEATS) == 4 and plan["plan_only"] is True
          and all(s.get("plan_only") is True for s in plan["seats"].values()))
    check("council flowx steps reference real division names",
          sum(1 for d in DIVISIONS
              if d["name"] in " ".join(plan["seats"]["flowx"]["steps"])) >= 3)
    check("council flow workspace drafts stay UNSENT",
          plan["seats"]["workspace-studio"]["sent"] is False
          and plan["seats"]["filmmaking"]["shot_count"] == 5
          and plan["seats"]["flowx"]["step_count"] == 8)
    council = council_verdict()
    check("council verdict full picture: core rests IDLE, ledger verified",
          council["verdict"] in VERDICT_ORDER
          and council["six_core"]["resting_state"] == "IDLE"
          and council["six_core"]["ledger_verified"] is True
          and council["trace_hash"] == dec1["trace_hash"])
    check("council flow gates separate from SIx 14 HOLD gates",
          len(COUNCIL_GATES) == 2 and len(HOLD_GATES) == 14
          and {g["name"] for g in COUNCIL_GATES} == {"live_flow_call", "flow_workspace_send"}
          and council_gate_check("live_flow_call") is not None
          and gate_check("live_flow_call") is None)

    # Division checks — exactly 2 per division = 50
    for div in DIVISIONS:
        check(f"division {div['id']:02d} {div['codename']} shape complete",
              all(div.get(k) not in (None, "", ()) for k in DIVISION_KEYS))
        model = division_model(div["id"])
        check(f"division {div['id']:02d} {div['codename']} model deterministic in range",
              model == division_model(div["id"]) and 0 <= model["score"] <= 100)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


# --------------------------------------------------------------------------
# Demo + CLI
# --------------------------------------------------------------------------

def demo():
    print("MON-TONOMOUS — 25 labs. One autonomous core.")
    print("Zero network latency — local in-memory core, measured microsecond lookups.")
    print()
    print(render_divisions())
    print(render_cycle())
    lat = latency_self_test()
    print(f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
          f"p95 {lat['p95_us']} us")
    print()
    print(render_arena())
    print()
    print(render_six())
    print()
    print(render_council())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="mon-conomous",
                                     description="Mon-Tonomous: 25 labs, one autonomous core.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    lane_p = sub.add_parser("lane")
    lane_p.add_argument("name")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    sub.add_parser("arena")
    sub.add_parser("six")
    sub.add_parser("core")
    sub.add_parser("argon")
    sub.add_parser("decider")
    flow_p = sub.add_parser("flow")
    flow_p.add_argument("topic", nargs="*", default=[])
    sub.add_parser("council")
    sub.add_parser("checks")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command == "lane":
        name = args.name.lower()
        if name not in BY_LANE:
            print(f"Unknown lane {args.name!r}. Lanes: {', '.join(LANES)}")
            return 1
        print(render_lane(name))
    elif args.command == "division":
        print(render_division(args.query))
    elif args.command == "route":
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command == "arena":
        print(render_arena())
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "flow":
        print(render_flow(" ".join(args.topic) if args.topic else "cycle"))
    elif args.command == "council":
        print(render_council())
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
