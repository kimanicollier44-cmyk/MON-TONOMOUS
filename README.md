# MON-TONOMOUS

![cover](assets/cover.png)

**25 Labs. One Autonomous Core. Zero Network Latency.**
*SIx Core Inside.*

Mon-Tonomous merges the 25 recommended repos approved by Darion Kellar into
ONE project, divided evenly: **5 lanes × 5 divisions**, every division with
the same data shape, the same helper pattern and exactly 2 checks each —
no lane gets a bigger build than another. Sitting above the divisions is
the **SIx Core**: Darion's SIx Neural Core (5-state machine, hash-chained
audit ledger, 14 HOLD gates, modality router) drives the whole system.

Pure Python standard library. Zero dependencies. Offline and deterministic.

## Architecture

```mermaid
flowchart TB
    SIX["SIx CORE — Neural Core state machine<br/>IDLE → LISTENING → THINKING → RESPONDING → LEARNING<br/>14 HOLD gates · hash-chained audit ledger · modality router"]
    COUNCIL["COUNCIL — Gemini Argon 4 DECIDER<br/>MAP → MODEL → STRESS → DECIDE · tighten-only · sha256 trace<br/>Google Flow PLAN-ONLY: FlowX · Workspace Studio · Filmmaking · DataX"]
    SPINE["MONAD SPINE — 10,000 TPS · 300 ms blocks · 600 ms finality<br/>mainnet 143 · testnet 10143 · sha256 cycle receipt"]
    R["O(1) ROUTER — dict indexes by id / name / lane / keyword"]
    Q["QUANTUM<br/>01-05"]
    SI["SI / AGENTS<br/>06-10"]
    CY["CYBERSECURITY<br/>11-15"]
    MO["MONAD / WEB3<br/>16-20"]
    IN["INFRA / BUILDER<br/>21-25"]
    SIX --> SPINE --> R
    COUNCIL --> SPINE
    R --> Q & SI & CY & MO & IN
```

The core is a local in-memory registry. Lookups are plain dict hits by id,
name, codename and lane — **zero network latency** by design (no network
calls, no disk I/O in lookup paths), with measured microsecond local
lookups (`latency` mode runs the self-test; it never claims literally
0.00 ms).

## The 25 divisions

| # | Division | Lane | Purpose |
|---|----------|------|---------|
| 01 | QuantumSearch-Lab | Quantum | Grover search and amplitude amplification lab |
| 02 | QuantumSpinLiquid-Lab | Quantum | Frustrated magnetism and spin-liquid state model |
| 03 | FloquetEngineering-Lab | Quantum | Periodically driven (Floquet) quantum system model |
| 04 | QuantumPolaron-Lab | Quantum | Electron-phonon coupling and polaron formation model |
| 05 | QuantumThermalization-Lab | Quantum | Eigenstate thermalization and quantum chaos model |
| 06 | AgentLoop-Lab | SI / Agents | Plan-Observe-Execute parent + sub-agent loop, failure points |
| 07 | SIx-Arena | SI / Agents | Head-to-head benchmark of Darion's 4 synthetic intelligences |
| 08 | PromptForge-Lab | SI / Agents | Trainer for the 94 prompt codes (full registry lives in ACD-Quantum) |
| 09 | DataSynth-Lab | SI / Agents | Deterministic synthetic data generator with quality scoring |
| 10 | VoiceAgent-Lab | SI / Agents | Voice, speaker, audio and Bluetooth pipeline model |
| 11 | CertPath-Lab | Cybersecurity | HTB certification path and career-layer planner |
| 12 | SOC-Sim-Lab | Cybersecurity | SOC analyst alert triage simulator |
| 13 | PentestPath-Lab | Cybersecurity | Authorised-testing-only pentest pipeline model |
| 14 | ThreatIntel-Lab | Cybersecurity | Threat prioritisation and investigation model |
| 15 | ZeroTrust-Lab | Cybersecurity | Identity-first zero-trust architecture model |
| 16 | MonadValidator-Lab | Monad / Web3 | MonadBFT validator quorum and 600 ms finality model |
| 17 | MonadBridge-Lab | Monad / Web3 | Cross-chain bridge risk model |
| 18 | MEVGuard-Lab | Monad / Web3 | MEV protection catalog and ordering model |
| 19 | WalletGuard-Lab | Monad / Web3 | Wallet quantum-exposure grading |
| 20 | ParallelExec-Lab | Monad / Web3 | Optimistic parallel execution model |
| 21 | RepoAudit-Lab | Infra / Builder | Repo sweep model: workflows, covers, tags, READMEs |
| 22 | DockFleet-Lab | Infra / Builder | Docker Hub fleet registry model |
| 23 | CoverForge-Lab | Infra / Builder | 2736×912 house-style cover specification generator |
| 24 | WorkflowForge-Lab | Infra / Builder | ci.yml + docker-publish.yml generator, tag verified vs repo |
| 25 | SecretGuard-Lab | Infra / Builder | Pre-push secret scanner model over supplied text only |

## SIx Core

Merged from Darion's real SIx project (kimanicollier44-cmyk/SIx; local
source `~/workspace/six/`):

- **45 Python modules** in `src/` — router, classifier, audit, fleet and
  neural core groups (sample modules: `neural_router.py`, `app_gateway.py`,
  `neural_core_interface.py`, `ledger_audit_logger.py`,
  `docker_fleet_registry.py`).
- **Neural Core state machine** ported from `neural_core_interface.py`:
  IDLE / LISTENING / THINKING / RESPONDING / LEARNING with the exact legal
  transition map — illegal transitions raise. `route()` runs
  LISTENING→THINKING→RESPONDING; `cycle()` runs THINKING, then LEARNING
  appends the cycle receipt to the ledger, and the core rests at IDLE.
- **Hash-chained audit ledger** (SIx ledger pattern): every cycle receipt
  is sha256-linked to the previous entry; `verify_ledger()` proves the
  chain and a tampered entry fails verification.
- **14 HOLD gates** form the gate layer (count grounded in SIx; the gate
  names in this build are modelled generically and labelled as modelled).
- **Router rules**: classify by modality (text / vision / audio / sensor /
  multimodal) → safety_blocked / neuromorphic_fast / local_slm / frontier.
- **Fleet registry snapshot**: 40 Docker images, 37 LIVE, 2,262 pulls,
  3 pending — **snapshot dated 2026-11-17**, frozen counts, never live.

Run `python main.py six` (or `core`) to render the core layer.

## Council — Gemini Pro Thinking Extended + Google Flow

The council layer sits beside the SIx core, above the Monad spine and the
25 divisions. Both seats are names-only and offline — no live model or
Flow call is ever made.

- **Gemini Argon 4 Extended Thinking — the DECIDER seat** (the Gemini Pro
  Thinking Extended seat, same pattern as ACD-Quantum's Argon layer):
  pipeline **MAP → MODEL → STRESS → DECIDE** over a Mon-Tonomous cycle.
  Thinking tiers by stakes: standard **2048**, high **8192**, final
  **32768**. **Tighten-only**: the decider may only move a verdict
  PROCEED → CAUTION → HOLD, never loosen one, never raise a score, and
  never override an SIx HOLD gate — a requested action blocked by an SIx
  gate forces the council verdict to **HOLD** regardless of scores.
  Every decision carries a **sha256 trace hash** (deterministic: same
  cycle, same hash). The base grade comes from the cycle mean score
  (≥ 80 PROCEED, ≥ 65 CAUTION, else HOLD); STRESS runs negative controls
  (a loosen attempt and a score-raise attempt, both rejected).
- **Google Flow — the PLAN-ONLY seat set** (4 seats): **FlowX** (an
  8-step flow graph whose steps name real Mon-Tonomous modes and real
  division names), **Workspace Studio** (draft documents, **UNSENT**),
  **Filmmaking** (a 5-shot storyboard plan, unrendered) and **DataX**
  (a data plan for a division's outputs). Every seat output carries
  `plan_only: True` — nothing is sent, rendered live or executed.
- **Council gates**: `live_flow_call` and `flow_workspace_send` are
  Mon-Tonomous **council gates**, counted separately — they are *not*
  SIx gates, and the SIx HOLD gate count stays exactly 14.

Run `python main.py council` for the full picture (SIx core state +
Argon verdict + trace + Flow status), `python main.py argon` (alias
`decider`) for the DECIDER alone, and `python main.py flow 16` for a
plan-only Flow plan for one division (`flow` alone plans the full cycle).

## Commands

```bash
python main.py              # demo
python main.py divisions    # all 25 divisions
python main.py lane quantum # one lane, scored
python main.py division 16  # one division by id, name or codename
python main.py route "validator quorum"   # O(1) keyword routing
python main.py cycle        # one deterministic 25-division pass + sha256 receipt
python main.py latency      # local lookup self-test (microseconds)
python main.py arena        # SIx-Arena: the 4 SIs head to head
python main.py six          # SIx core layer (alias: core)
python main.py council      # council: SIx core + Argon verdict + Flow status
python main.py argon        # Gemini Argon 4 DECIDER (alias: decider)
python main.py flow 16      # Google Flow PLAN-ONLY plan for a division
python main.py checks       # full CHECKS run
```

## Install

No install. Requirements: **none** — Python 3.12 standard library only.

```bash
python -m pytest -q   # test suite (pytest is a dev-only tool)
```

Docker:

```bash
docker build -t mon-conomous .
docker run --rm mon-conomous
```

## Honest scope

- Every division is an **offline model** — catalog data, deterministic
  computations and simulators. Nothing calls a live vendor, chain, cloud
  or model API, and nothing executes exploits, scans live targets or
  moves money. PentestPath-Lab is an authorised-testing pipeline *model*
  only. SecretGuard-Lab scans only text you supply to it.
- The council seats are **offline models too**: the Argon DECIDER is a
  deterministic local decision model under a names-only seat label (no
  Gemini API call — the key is presence-checked by name only, its value
  never read), and every Google Flow output is a plan only.
- **Zero latency means zero NETWORK latency**: the core is local and
  in-memory; local lookups are measured in microseconds and reported
  honestly by `latency_self_test()`. No claim of literal 0.00 ms is made.
- Monad figures are the verified ones only: 10,000 TPS, 300 ms blocks,
  600 ms finality, mainnet 143, testnet 10143.
- PromptForge is summary-level by design — the full 94-code registry
  (14 Claude + 80 Gemini) lives in ACD-Quantum, Merge 9.
- CertPath's source example certificates were held by Kevin Roberts,
  **not** Darion Kellar; the cert codes and path are catalogued, the
  holder is labelled exactly as printed on the source.
- The SIx fleet numbers are a **snapshot dated 2026-11-17**, not live
  Docker Hub counts.
- SIx-Arena scores are a deterministic benchmark model built from the
  verified facts of the 4 SIs (SIx 45 modules; Xx0z live 4-provider
  fan-out, 71 tests; Cynefin solver 4 solvers, 56 tests, 86 checks;
  MilkyWave.SI 1,109 lines, 19 tests, 48 checks).

By Darion Kellar.
