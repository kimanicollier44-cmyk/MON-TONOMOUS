# MON-TONOMOUS

![cover](assets/cover.png)

**25 Labs. One Autonomous Core. Zero Network Latency.**
*SIx Core Inside.*

Mon-Tonomous merges the 25 recommended repos approved by Darion Kellar into
ONE project, divided evenly: **5 lanes × 5 divisions**, every division with
the same data shape, the same helper pattern and exactly 2 checks each —
no lane gets a bigger build than another. Sitting above the divisions is
the **SIx Core**: Darion's SIx Neural Core (5-state machine, hash-chained
audit ledger, 14 HOLD gates, modality router) drives the whole system,
and a **council** — the Gemini Argon 4 Extended Thinking DECIDER plus
Google Flow plan-only seats — grades every full cycle.

Pure Python standard library. Zero dependencies. Offline and deterministic.

## 🧰 Tech Stack Badges & Full Architecture Tech Stack

![Python](https://img.shields.io/badge/python-3.12-blue)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-34%20passed-brightgreen)
![Checks](https://img.shields.io/badge/checks-93%2F93-brightgreen)
![Mode](https://img.shields.io/badge/mode-offline%20deterministic-green)
![Docker](https://img.shields.io/badge/docker-python%3A3.12--slim-blue)
![Platform](https://img.shields.io/badge/platform-any%20OS-lightgrey)
![Monad](https://img.shields.io/badge/Monad-10k%20TPS%20modelled-purple)
![Latency](https://img.shields.io/badge/latency-zero%20network-red)

![CI](https://github.com/kimanicollier44-cmyk/MON-TONOMOUS/actions/workflows/ci.yml/badge.svg)
![Docker Publish](https://github.com/kimanicollier44-cmyk/MON-TONOMOUS/actions/workflows/docker-publish.yml/badge.svg)

> The two workflow badges light up once the workflow files are pasted into
> `.github/workflows/` on this repo (owner step — the GitHub App cannot
> write workflow files). Every other badge above is a static fact badge
> for what this build actually is.

### 💻 Core Programming Languages & Core Systems

- **Python 3.12** — the whole system is **one `main.py`, 1,304 lines**,
  pure standard library (`argparse`, `hashlib`, `json`, `time`, `math`,
  `random` with fixed seeds — nothing else).
- **Deterministic offline core**: same input → same output → same sha256,
  on every run, on every machine. No clocks, no network, no randomness
  without a fixed seed in any scoring path.
- **One registry, one engine**: a single `DIVISIONS` table drives all 25
  divisions; one generic engine scores every division the same way.

### ⛓️ Web3 & Infrastructure

- **Monad — modelled, never called live**: 10,000 TPS, 300 ms blocks,
  600 ms finality, mainnet chain id 143, testnet chain id 10143. The
  Monad lane (divisions 16–20) models MonadBFT quorum, bridge risk, MEV
  protection, wallet quantum exposure and optimistic parallel execution
  against those verified figures only.
- **SIx council architecture**: the SIx Neural Core state machine +
  hash-chained audit ledger form the control layer; the Gemini Argon 4
  DECIDER and Google Flow plan-only seats form the council layer.

### ⚙️ Platform Support & Hardware Architecture

- **Any OS that runs Python 3.12 or Docker**: Linux, macOS, Windows.
- **x86_64 and ARM** (the Docker base `python:3.12-slim` is multi-arch).
- **No GPU. No network. No special hardware.** The full system runs on a
  laptop, a phone-hosted Python, or a $5 VPS core.

### ⚡ Low-Level Infrastructure & Performance

- **O(1) routing**: dict indexes by division id, name, codename, lane
  and keyword — a lookup is a plain dict hit, never a scan.
- **In-memory registry**: no disk I/O in any lookup path.
- **Latency self-test** (`python main.py latency`, `time.perf_counter_ns`,
  2,000 lookups): measured **mean 0.204 µs, p95 0.231 µs** on the build
  machine — the self-test is the source of truth and reports the real
  number on yours. This is zero **network** latency by design; literal
  0.00 ms is never claimed.
- **sha256 hash-chained audit ledger**: every cycle receipt is linked to
  the previous entry; tampering with any entry breaks verification.

### 🛠️ DevOps & Build Tools

- **Docker**: `python:3.12-slim` image; `CMD ["python", "main.py"]` runs
  the demo.
- **GitHub Actions**: CI (pytest + CLI smoke tests) and Docker Publish
  workflows — delivered with the project, pasted by the repo owner into
  `.github/workflows/` (the GitHub App cannot write workflow files).
- **pytest**: 34 tests, dev-only. Runtime needs nothing.

### ☁️ Cloud Providers

**No cloud providers.** Mon-Tonomous runs fully offline/local. Docker Hub
is only the distribution channel for the container image — nothing in the
system calls AWS, GCP, Azure or any hosted API.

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

## What this does?

A real run, step by step. Every command and output below is from the
actual build — nothing is mocked up for this README.

**Step 1 — See the whole system.** All 25 divisions, grouped by lane:

```bash
python main.py divisions
```

```text
MON-TONOMOUS — 25 divisions, 5 lanes x 5, evenly divided

[Quantum]
  01 QuantumSearch-Lab                      Grover search and amplitude amplification lab
  02 QuantumSpinLiquid-Lab                  Frustrated magnetism and quantum spin-liquid state model
  ...
[Monad / Web3]
  16 MonadValidator-Lab                     MonadBFT validator quorum and 600 ms finality model
  ...
```

**Step 2 — Score one lane.** Each division's model runs and is graded
STRONG / STEADY / DEVELOPING:

```bash
python main.py lane quantum
```

```text
Quantum — mean score 63.2
  01 QuantumSearch-Lab                      grover success probability: 85 (STRONG)
  02 QuantumSpinLiquid-Lab                  spin-liquid phase score: 59 (DEVELOPING)
  03 FloquetEngineering-Lab                 floquet heating rate: 50 (DEVELOPING)
  04 QuantumPolaron-Lab                     polaron binding energy: 56 (DEVELOPING)
  05 QuantumThermalization-Lab              level spacing ratio: 66 (STEADY)
```

**Step 3 — Look up one division** by id, name or codename — a plain
O(1) dict hit:

```bash
python main.py division 16
```

```text
16 MonadValidator-Lab (MONVALIDATOR) — Monad / Web3
Purpose: MonadBFT validator quorum and 600 ms finality model
Model: chain consensus model | Focus: monadbft quorum
Inputs: validator count, stake seed -> Outputs: quorum result, finality model
Key metric: quorum threshold = 96 (STRONG)
```

**Step 4 — Route a plain-language query.** The keyword router lands on
the same division without you knowing its id:

```bash
python main.py route "validator quorum"
```

```text
16 MonadValidator-Lab (MONVALIDATOR) — Monad / Web3
... (same division card as Step 3)
```

**Step 5 — Check the latency claim yourself.** 2,000 lookups, timed with
`perf_counter_ns`:

```bash
python main.py latency
```

```text
{
  "lookups": 2000,
  "mean_us": 0.204,
  "p95_us": 0.231,
  "note": "zero network latency — local in-memory core, measured microsecond lookups"
}
```

(Numbers from the build machine; yours will differ slightly — the
self-test always reports the real measured values.)

**Step 6 — Run the full cycle.** All 25 divisions run in id order
through the SIx core (THINKING → LEARNING), and the pass is stamped with
a deterministic sha256 receipt:

```bash
python main.py cycle
```

```text
Mon-Tonomous cycle: 25 divisions in id order, mean score 73.76, receipt sha256 cbb348f6f545f2c07d2c7aa5be7e186449d86a40d5a0b8346af01e83897d54ab
```

**Step 7 — Inspect the SIx core.** The state machine, gates, router and
the dated fleet snapshot:

```bash
python main.py six
```

```text
SIx CORE — the core layer above Mon-Tonomous's 25 divisions
Source: SIx (kimanicollier44-cmyk/SIx) — 45 modules (router, classifier, audit, fleet, neural core)
Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING
HOLD gates: 14 (SIx gate layer; names modelled)
Fleet registry (snapshot dated 2026-11-17 — frozen counts, NOT live): 40 images, 37 LIVE, 2262 pulls, 3 pending
```

**Step 8 — Get the council verdict.** The cycle receipt is appended to
the hash-chained audit ledger (and the chain verified), then the Argon
DECIDER grades that exact cycle — tighten-only, with a sha256 trace:

```bash
python main.py council
```

```text
MON-TONOMOUS COUNCIL — SIx core + Argon DECIDER + Google Flow
SIx core: rests at IDLE, ledger verified True, 14 HOLD gates
Argon DECIDER: base CAUTION -> verdict CAUTION (tier 32768, tighten-only)
Trace sha256: 9ca1a06edbc53bafed544bb94269d70bcfe79d29ead67822dccfad87ea2f6e62
Google Flow: plan-only, seats: FlowX, Workspace Studio, Filmmaking, DataX
  Required: Lift DEVELOPING divisions before a PROCEED verdict: QuantumSpinLiquid-Lab, FloquetEngineering-Lab, QuantumPolaron-Lab, MEVGuard-Lab.
```

The verdict is **CAUTION**, not PROCEED — the decider names the 4
DEVELOPING divisions that must improve first. It can tighten a verdict;
it can never loosen one, and an SIx HOLD gate would force HOLD outright.

**Step 9 — Ask the DECIDER alone, or get a Flow plan.**

```bash
python main.py argon      # DECIDER detail: MAP -> MODEL -> STRESS -> DECIDE, tier, trace
python main.py flow 16    # PLAN-ONLY Flow plan for MonadValidator-Lab
```

```text
GOOGLE FLOW — PLAN-ONLY plan for MonadValidator-Lab
Nothing is sent, rendered live or executed.
[FlowX] 8-step graph:
  1. Route the request with the O(1) router (route mode) to MonadValidator-Lab
  2. Score MonadValidator-Lab with the generic division engine (division mode)
  ...
[Workspace Studio] drafts (UNSENT): MonadValidator-Lab — council summary (draft, UNSENT); ...
[Filmmaking] 5-shot storyboard plan: ...
[DataX] data plan: ... Export plan only — no live DataX call
```

**Step 10 — Compare the 4 SIs, then prove the whole build.**

```bash
python main.py arena     # SIx-Arena: Darion's 4 synthetic intelligences head to head
python main.py checks    # CHECKS 93/93 (50 division + 32 core + 11 council)
python main.py demo      # the guided tour (default when no mode is given)
```

## Flowcharts — one per script

### `main.py` — the whole system in one file

```mermaid
flowchart TB
    CLI["main / argparse dispatch"] --> MODES{"mode"}
    MODES --> LOOKUP["divisions / lane / division"]
    MODES --> ROUTE["route — keyword index"]
    MODES --> CYCLE["cycle — 25 divisions in id order"]
    MODES --> LAT["latency — perf_counter_ns self-test"]
    MODES --> ARENA["arena — SIx-Arena view"]
    MODES --> SIXM["six / core — SIx layer render"]
    MODES --> COUNCILM["argon / flow / council"]
    MODES --> CHECKS["checks — run_checks"]
    MODES --> DEMO["demo / no args"]
    REG["DIVISIONS registry + BY_ID / BY_NAME / BY_CODENAME / BY_LANE indexes"] --> LOOKUP
    REG --> ROUTE
    ENG["generic division engine — deterministic score per division"] --> CYCLE
    LOOKUP --> ENG
    CORE["MonTonomousCore — 5-state machine"] --> CYCLE
    CYCLE --> LEDGER["AuditLedger — sha256 hash chain + receipt"]
    LEDGER --> ARGON["Argon DECIDER — MAP MODEL STRESS DECIDE, tighten-only"]
    ARGON --> VERDICT["council verdict + sha256 trace"]
    FLOW["Google Flow — 4 plan-only seats"] --> COUNCILM
```

### `tests/test_main.py` — what the test suite exercises

```mermaid
flowchart LR
    PYTEST["pytest collects 34 tests"] --> IMPORT["import main as m"]
    IMPORT --> REG["registry: 25 divisions, 5 lanes x 5, equal key shape"]
    IMPORT --> IDX["O(1) indexes complete"]
    IMPORT --> ROUTER["router hits all 5 lanes (parametrised)"]
    IMPORT --> LAT["latency sanity: mean under 1 ms"]
    IMPORT --> CYC["cycle receipt deterministic, order 1..25"]
    IMPORT --> RENDER["every lane renders (parametrised)"]
    IMPORT --> SIXT["SIx core: legal walk, illegal raises, ledger verify + tamper, 14 gates"]
    IMPORT --> COUNCILT["council: tiers, tighten-only, gate forces HOLD, Flow plan-only"]
    IMPORT --> GUARDS["SecretGuard fixture flagged, DataSynth deterministic"]
    REG --> PASS["34 passed"]
    ROUTER --> PASS
    SIXT --> PASS
    COUNCILT --> PASS
```

### `conftest.py` — the 3-line path bootstrap

```mermaid
flowchart LR
    START["pytest starts"] --> CONF["conftest.py loaded first"]
    CONF --> PATH["project root inserted into sys.path"]
    PATH --> IMP["tests can import main"]
    IMP --> RUN["test session runs against the real main.py"]
```

### `Dockerfile` — image build layers

```mermaid
flowchart TB
    BASE["FROM python:3.12-slim"] --> WD["WORKDIR /app"]
    WD --> C1["COPY main.py"]
    C1 --> C2["COPY README.md ABOUT.txt"]
    C2 --> CMD["CMD python main.py — runs the demo"]
    CMD --> RUN["docker run: full system, offline, no ports, no env needed"]
```

## Why is this cool?

1. **25 projects, one file.** Five lanes of labs that would normally be
   25 separate repos run as a single 1,304-line stdlib program.
2. **Perfectly even architecture.** Every division has the identical
   data shape, helper pattern and check count — the balance is enforced
   by tests, not by eyeballing.
3. **Zero network latency, honestly.** No network calls exist to be
   slow; local lookups measure ~0.2 µs and the system proves it with a
   built-in self-test instead of asking you to believe a slogan.
4. **A real state machine drives it.** The SIx Neural Core's legal
   transition map means the core literally cannot be in two states at
   once — illegal moves raise.
5. **Tamper-evident by construction.** Cycle receipts live in a sha256
   hash-chained ledger; edit any past entry and verification fails.
6. **A decider that can only say "be more careful."** The Argon council
   seat is tighten-only — it can downgrade PROCEED to CAUTION or HOLD,
   never the reverse, and it cannot override a HOLD gate.
7. **Every decision is reproducible.** Same cycle → same receipt → same
   verdict → same trace hash, on any machine, forever.
8. **Plans that can't leak.** Google Flow outputs are plan-only down to
   the data structure (`plan_only: True`, drafts marked UNSENT) — the
   system cannot accidentally send or publish anything.
9. **It grades itself honestly.** The showcase run's council verdict is
   CAUTION with named weak divisions — not a rigged PROCEED.
10. **Zero install friction.** No pip installs, no API keys, no accounts:
    clone it and `python main.py` works, offline, anywhere Python 3.12
    runs.

## What problems this solves?

1. **Problem:** 25 separate lab repos drift apart — different shapes,
   different quality, no common interface.
   **Solution:** one registry + one engine; every division is the same
   shape, so anything that works for one works for all 25.
2. **Problem:** "Zero latency" claims in AI tooling are usually
   marketing over a network round-trip.
   **Solution:** remove the network entirely — in-memory dict lookups
   measured in microseconds, with the measurement built into the tool.
3. **Problem:** Multi-agent systems act without an auditable trail.
   **Solution:** every full cycle is receipted and appended to a
   hash-chained ledger that anyone can re-verify.
4. **Problem:** AI deciders quietly loosen safety verdicts under
   pressure or flattering inputs.
   **Solution:** tighten-only verdict logic, enforced and tested —
   loosening is structurally impossible, and STRESS negative controls
   prove it on every run.
5. **Problem:** Safety gates get bypassed by whichever component shouts
   loudest.
   **Solution:** SIx HOLD gates outrank every score — a gated action
   forces a HOLD council verdict regardless of division performance.
6. **Problem:** Planning tools send drafts, posts and files before a
   human has reviewed them.
   **Solution:** the Flow layer is plan-only by construction; drafts are
   labelled UNSENT in the data itself, and the send paths sit behind
   council gates.
7. **Problem:** Benchmarks of your own systems get cherry-picked.
   **Solution:** SIx-Arena scores all 4 of Darion's SIs with one
   deterministic model built from their verified facts — same ruler for
   everyone.
8. **Problem:** Career/cert planning (HTB path, career layers) lives in
   scattered screenshots and posts.
   **Solution:** CertPath-Lab catalogues the 8 certs and the path as
   queryable data — with the source holder labelled correctly.
9. **Problem:** Secrets leak into public repos via one careless commit.
   **Solution:** SecretGuard-Lab models a pre-push scan over supplied
   text, flagging key-shaped fixtures before they land.
10. **Problem:** Demos depend on live APIs, keys and quotas, so they
    break exactly when you show them.
    **Solution:** everything is an offline deterministic model — the
    demo runs identically with the Wi-Fi off.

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

## How to install this?

No dependencies to install — but here is the full path, step by step:

1. **Clone this repo** (GitHub copy — the repo name is stored in
   capitals on GitHub):

   ```bash
   git clone https://github.com/kimanicollier44-cmyk/MON-TONOMOUS.git
   cd MON-TONOMOUS
   ```

2. **Run it with plain Python** (3.12+):

   ```bash
   python main.py            # demo
   python main.py checks     # CHECKS 93/93
   python main.py council    # the council verdict
   ```

3. **Run the test suite** (pytest is the only tool you need to add,
   and only for testing):

   ```bash
   pip install pytest
   python -m pytest -q       # 34 passed
   ```

4. **Or run it in Docker.** The Docker Hub image name is
   **credkellar/mon-tonomous** — Docker Hub lives under Darion's
   credkellar account, while this GitHub copy lives under
   kimanicollier44-cmyk. Same project, two homes, on purpose:

   ```bash
   docker build -t credkellar/mon-tonomous:latest .
   docker run --rm credkellar/mon-tonomous:latest
   ```

   Once the owner pastes the workflows and the first Docker Publish run
   completes, `docker pull credkellar/mon-tonomous:latest` works too.

## Requirements

- **Python 3.12+** — standard library only. **Zero runtime
  dependencies** (`requirements.txt` says exactly that).
- **pytest** — only to run the test suite (dev/test, never imported by
  `main.py`).
- **Docker** — optional, only for the container run.
- No API keys, no accounts, no network access, no GPU.

## Full project structure

```text
MON-TONOMOUS/
├── main.py                  # the whole system: registry, engine, SIx core, council, CLI (1,304 lines)
├── tests/
│   └── test_main.py         # 34 pytest tests: registry, router, latency, cycle, SIx core, council
├── conftest.py              # puts the project root on sys.path so tests import main
├── Dockerfile               # python:3.12-slim, copies main.py + README + ABOUT, CMD runs the demo
├── requirements.txt         # zero runtime dependencies (pytest noted as dev-only)
├── README.md                # this file
├── ABOUT.txt                # the exactly-350-character repo description
├── .gitignore               # __pycache__, pytest cache, venvs, egg-info, .DS_Store
├── assets/
│   └── cover.png            # 2736x912 cover — uploaded by the repo owner (the App cannot push binaries)
└── .github/
    └── workflows/           # pasted by the repo owner (the App cannot write workflow files)
        ├── ci.yml           # pytest + CLI smoke tests on push / PR
        └── docker-publish.yml  # builds + pushes credkellar/mon-tonomous:latest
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
