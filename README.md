<div align="center">

<h1>GUMA Motion Studio</h1>
<h3>Multi-Scenario Whole-Body Motion Orchestration, Neural Seam Stitching, and 50 Hz Physics Anti-Jitter Repair for Humanoid Fleets</h3>

<p>
  <strong>🌎 English</strong> | <a href="README_zh.md">🇨🇳 简体中文</a>
</p>

<p>
  <img src="https://img.shields.io/badge/Platform-Unitree_G1_(29--DoF)-0F172A?style=flat-square" alt="Platform Unitree G1 29-DoF">
  <img src="https://img.shields.io/badge/Control_Rate-50_Hz_Closed--Loop-2563EB?style=flat-square" alt="50 Hz Closed-Loop">
  <img src="https://img.shields.io/badge/Motion_Bank-140%2C966_Clips-0D9488?style=flat-square" alt="140,966 Clips">
  <img src="https://img.shields.io/badge/Open_CLI-audit__seam__continuity.py_(18_Tests)-0284C7?style=flat-square" alt="Open CLI 18 Tests">
  <img src="https://img.shields.io/badge/Core_Engine-Coming_Soon-D97706?style=flat-square" alt="Core Engine Coming Soon">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0_(Docs)-475569?style=flat-square" alt="Apache-2.0 Docs"></a>
</p>

<p>
  <a href="#open-standard-cli-1-second-seam--anti-jitter-audit"><strong>Quickstart CLI</strong></a> ·
  <a href="#abstract"><strong>Abstract</strong></a> ·
  <a href="#method"><strong>Method</strong></a> ·
  <a href="#system-comparison"><strong>Comparison</strong></a> ·
  <a href="#hardware-demonstrations"><strong>Demonstrations</strong></a> ·
  <a href="#release-roadmap"><strong>Roadmap</strong></a> ·
  <a href="#citation"><strong>Citation</strong></a>
</p>

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/gif_guma_motion_studio_orchestration.gif" width="100%" alt="GUMA Motion Studio Multi-Scenario Orchestration, Neural Seam Stitching, and 50 Hz Anti-Jitter Demo">
  </a>
  <br>
  <sub><em>Multi-robot <code>MotionBricks M1 (~19 ms/seam)</code> orchestration timeline, 50 Hz <code>SONIC v1.1</code> physics anti-jitter repair, and real Unitree G1 single-leg Tai Chi balance &mdash; <strong><a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">click to watch the full 1080p film (34 s, MP4)</a></strong>.</em></sub>
</p>

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="100%" alt="GUMA Motion Studio System Architecture">
  </a>
  <br>
  <sub><em>Figure 1: End-to-end architecture of GUMA Motion Studio — from multi-scenario intent/audio ingestion and relational fleet planning through deterministic seam certification, MotionBricks M1 neural transition synthesis (~19 ms/seam), and 50 Hz SONIC v1.1 / MuJoCo closed-loop physics anti-jitter &amp; balance repair prior to per-robot execution.</em></sub>
</p>

</div>

---

## Open-Standard CLI (1-Second Seam &amp; Anti-Jitter Audit)

Audit any **`perf_program/v1`** 50 Hz robot trajectory JSON for clip-to-clip joint angular velocity/acceleration spikes, 3rd-derivative jerk/jitter RMS, pelvis height (`>= 0.55 m`), foot-ground penetration, sustained tilt damping (`>= 60° / 0.30 s`), and multi-robot separation (`>= 0.45 m`) — pure Python `3.10+` standard library (`0` dependencies):

```bash
git clone https://github.com/guma-robots/guma-motion-studio.git && cd guma-motion-studio

# 1. Audit the sample 2-robot 50 Hz Tai Chi trajectory (JSON, Markdown, or standalone HTML)
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json --format markdown
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json --export-html audit_report.html

# 2. Run the full 18-test continuity & safety invariant suite
python3 -IB -m unittest discover -s tests -v
```

> **Scope &amp; IP Boundary**: `tools/audit_seam_continuity.py` implements only public `perf_program/v1` / `seam_contract/v1` kinematic &amp; safety checks. Proprietary `MotionBricks M1` / `SONIC v1.1` neural checkpoints and orchestrator binaries are not distributed here.

---

## Abstract

Deploying expressive, dynamic whole-body behaviors on physical bipedal humanoids remains constrained by three coupled systems challenges:

1. **Multi-scenario orchestration beyond isolated clips** — spanning adversarial martial arts &amp; sparring, narrative stage drama, interactive human-robot theater, multi-agent formations, and music-synchronized ensembles;
2. **Continuous multi-clip stitching** — joining heterogeneous motion phrases with distinct tempos, root velocities, and support stances without abrupt joint-velocity spikes or visual popping; and
3. **Closed-loop physics feasibility &amp; anti-jitter repair** — removing high-frequency kinematic jitter, foot-floor penetration, upper-limb self-collisions, and CoM drift so references track stably on real 29-DoF humanoid hardware.

**GUMA Motion Studio** addresses these bottlenecks through a unified, physics-first authoring and verification architecture targeting the **Unitree G1 (29-DoF)** humanoid platform. Built atop a curated **140,966-clip** motion library and **57,321** tempo-certified phrase segments, the system integrates: (i) an **AI multi-scenario orchestrator** (`perf_program/v1`) supporting **7 scenario formats** and **1–12 synchronized robots** across 5 parametric formations; (ii) a **two-pass certified transition graph + `seam_contract/v1` + MotionBricks M1 resident neural bridge** generating dynamically consistent seams in **`~19 ms/seam`**; and (iii) an **8-node 50 Hz SONIC v1.1 / MuJoCo closed-loop physics anti-jitter &amp; balance-repair gate** enforcing hard foot-ground, upper-limb self-collision (`ArmGuard`), inter-robot spacing (`>= 0.45 m`), pelvis height (`>= 0.55 m`), and tilt-damping (`>= 60° / 0.3 s`) envelopes prior to hardware execution.

> **Repository Scope**: This repository publishes the system architecture, algorithmic methodology, safety invariants, engineering benchmarks, and verified hardware demonstrations. Core orchestrator binaries and trained neural/RL weights are not hosted here; public evaluation benchmarks and interface schemas are scheduled under the [Release Roadmap](#release-roadmap).

---

## Method

### 1. Multi-Scenario AI Orchestration (`perf_program/v1` · 7 Formats · 1–12× Fleet)

Rather than treating humanoid motion as a static playlist of pre-baked clips, GUMA Motion Studio compiles multi-robot behaviors into a structured multi-track timeline program (`perf_program/v1`):

- **7 Integrated Scenario Formats**:
  1. **Multi-Robot Group Performance &amp; Martial Arts** — Tai Chi, rhythmic ensembles, and synchronized multi-agent formations;
  2. **Adversarial Combat &amp; Duel Sparring** — two-agent exclusion and counter-move graph scheduling with energy-arc pacing;
  3. **Narrative Robot Stage Play** — multi-character cue-synchronized blocking, speech alignment, and expressive gestures;
  4. **Interactive Theater &amp; Role-Play** — branching audience-responsive behavioral states;
  5. **LRC-Synced Vocal &amp; Expressive Stage** — lyric-timestamped upper-body and stance alignment;
  6. **Solo Expressive Presentation / Stand-Up** — conversational gesture synthesis aligned with speech prosody;
  7. **Dual-Robot Interactive Dialogue (Co-Hosting / Manzai)** — turn-taking gaze, gesture, and stance coordination.
- **Structured Multi-Agent Motion Foundation**:
  - **140,966** indexed motion assets across 5 semantic categories (simulation and curation bank; hardware dispatch strictly gated per clip);
  - **57,321** choreography phrase segments audited across **`0.8× / 1.0× / 1.25×`** certified tempo-retime bands;
  - **1,884** native multi-agent world-coordinate group sequences (**6,531** individual member tracks) preserving real spatial interaction instead of duplicated single-robot clones.
- **Relational Fleet Planning (`1–12×` Unitree G1)**:
  - Audio/cue decomposition extracts BPM, beat grids, bars, and section energy ranks (`verse`, `chorus`, `bridge`);
  - Supports **`unison`**, **`mirror`**, **`canon`**, and **`pair/chain`** inter-robot relations across **5 parametric formations** (Line, V-Shape, Diamond, Dual-Row, Arc) with continuous **`>= 0.45 m`** minimum inter-robot shoulder clearance.

### 2. Deterministic Seam Contract &amp; MotionBricks M1 Neural Stitching

Concatenating heterogeneous motion clips directly induces step discontinuities in joint velocities and root momentum that destabilize bipedal tracking controllers. GUMA Motion Studio introduces a two-pass certification funnel paired with a three-tier seam solver:

- **Two-Pass Certification Funnel**:
  - *Pass 1 (Phrase Certification)*: Audits candidate motion phrases individually against hardware joint limits, foot-ground penetration hard constraints, and closed-loop tracking residuals.
  - *Pass 2 (Edge Graph Certification)*: Builds a directed transition graph strictly over Pass-1-certified phrases and validates transition edges under bounded tempo warping and stance-compatibility constraints.
- **Explainable Seam Contract (`seam_contract/v1`)**:
  - Evaluates candidate timeline placements instantaneously prior to full synthesis, returning a typed verdict (`ok` | `ok_with_retime` | `reject`), machine-readable reason codes, and certified tempo-retime ratios with beat-folding invariance.
- **Three-Tier Seam Resolution (`edge` → `m1` → `m0s` + Plan-Layer Auto-Repair)**:
  1. **`edge` (Certified Graph Edge)**: Zero-synthesis direct transition whenever a pre-certified edge links two phrases;
  2. **`m1` (MotionBricks M1 Resident Neural Bridge)**: For unlinked pairs, a warm resident GPU inference service consumes outgoing and incoming boundary context windows and synthesizes pose- and velocity-continuous transition frames in **`~19 ms/seam`** (eliminating `~15 s` cold-start latency), resampled cleanly to **50 Hz**;
  3. **`m0s` (Deterministic Fallback) &amp; Planner Ban-Loop**: If any synthesized seam fails downstream closed-loop physics verification, the planner automatically bans the offending `(phrase, bar)` edge and re-plans around it instead of forwarding an unstable transition.

### 3. 50 Hz Closed-Loop Physics Anti-Jitter &amp; Balance Repair

Monocular video-to-motion retargeting and neural seam synthesis inevitably introduce kinematic jitter, foot skating, arm-torso intersections, and CoM drift. GUMA Motion Studio enforces physics simulation as a **mandatory compiler pass**:

- **8-Node 50 Hz MuJoCo + SONIC v1.1 Closed-Loop Verification**:
  - Every authored or retargeted sequence executes in closed loop under the 29-DoF whole-body tracking controller at **50 Hz**, producing physically consistent, jitter-suppressed joint references and auditing tracking error before export.
- **Hard Physics &amp; Hardware Safety Invariants**:
  - **Foot-Ground Penetration Hard Reject**: Clips exhibiting unphysical floor penetration or excessive foot slip are blocked fail-closed during certification;
  - **`ArmGuard` Upper-Limb Envelope**: Enforces continuous clearance between forearms, torso, and head across high-velocity swings;
  - **Balance, Damping &amp; E-Stop Envelope**: Enforces pelvis-height lower bound (`>= 0.55 m`), tilt-angle monitoring in simulation, hardware-level damping protection (`>= 60°` sustained for `0.3 s`), and an independent emergency stop path (`<= 0.96 s`);
  - **Multi-Robot Anti-Collision Gate**: Validates pairwise separation (`>= 0.45 m`) across all `1–12` robot tracks at every 50 Hz timestep.
- **Simulation-Only Web Authoring Isolation**:
  - Authoring sessions run strictly in physics simulation (live hardware dispatch disabled at the web layer). Only fully certified trajectories are exported as time-aligned per-robot execution bundles for local-LAN fleet execution.

---

## System Comparison

| Engineering Dimension | Manual Keyframe / Mocap Retargeting | Single-Clip Replay Systems (e.g., UniUni-Style Playback) | **GUMA Motion Studio** |
| :--- | :--- | :--- | :--- |
| **Scenario Scope** | Custom per-project scripting; weeks per routine | Pre-baked isolated single clips (walk / wave / fixed routines) | **7 integrated scenario formats** (`perf_program/v1`: sparring, stage play, interactive theater, martial arts, vocal, dialogue, ensembles) |
| **Multi-Clip Stitching** | Manual curve blending in DCC tools (Blender / Maya) | Hard stop-and-reset between clips or rigid linear macros | **Two-pass certified graph + `seam_contract/v1` + MotionBricks M1 neural bridge (`~19 ms/seam`)** |
| **Physics &amp; Anti-Jitter** | Kinematic only; stability discovered on hardware | Relies on static pre-tuned per-clip playback | **Mandatory 50 Hz SONIC v1.1 / MuJoCo closed-loop pass**, foot-ground hard reject, `ArmGuard`, planner auto-repair |
| **Multi-Robot Fleet Control** | Manual per-unit offset duplication | Single-unit trigger or unsynchronized broadcast | **1–12× Unitree G1** relational planning (`unison`/`mirror`/`canon`), **5 formations**, `>= 0.45 m` collision gate |
| **Motion Asset Scale** | Small ad-hoc lab folders (tens of clips) | Fixed factory preset pack | **140,966** indexed clips · **57,321** tempo-audited phrases (`0.8×/1.0×/1.25×`) · **1,884** multi-agent sequences |
| **Safety &amp; Isolation** | Operator-dependent | Basic controller limits | Simulation-only web isolation, pelvis `>= 0.55 m`, `>= 60°/0.3 s` tilt damping, `<= 0.96 s` independent E-Stop |

<sub><em>Hardware Scope Note: All dynamic whole-body orchestration and multi-robot execution benchmarks documented here target the <strong>Unitree G1 (29-DoF)</strong> humanoid platform. Full-size H2 / H2-X platforms are scoped strictly to static showcase, bipedal research, and custom SDK integration.</em></sub>

---

## Hardware Demonstrations

> Click any preview below to view the full **1080p** real-hardware / physics-verification recording.

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="94%" alt="GUMA Motion Studio Multi-Scenario Orchestration, MotionBricks M1 Seam Stitching and 50 Hz Physics Anti-Jitter Film">
  </a><br>
  <strong>System Overview Film: 7-Format Multi-Scenario Orchestration, MotionBricks M1 (~19 ms/seam) &amp; 50 Hz SONIC v1.1 Anti-Jitter (1080p)</strong><br>
  <sub>End-to-end hardware &amp; closed-loop physics verification walkthrough (<a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">Watch 1080p MP4 · 34 s</a>)</sub>
</p>

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_motion_studio_retarget_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_motion_studio_retarget.gif" width="100%" alt="50 Hz Video-to-Motion Retargeting and Anti-Jitter"></a><br>
      <strong>1. 50 Hz Video-to-Motion Retargeting &amp; Anti-Jitter</strong><br><sub>Monocular video ingestion → 29-DoF G1 retargeting → closed-loop physics anti-jitter pass</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_battle_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_battle.gif" width="100%" alt="Dual-G1 Dynamic Combat and Sparring"></a><br>
      <strong>2. Dual-G1 Dynamic Combat &amp; Sparring</strong><br><sub>High-impulse adversarial sparring with real-time balance recovery and upper-limb envelope protection</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_sim2real_robustness_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_sim2real_robustness.gif" width="100%" alt="Sim-to-Real Physics Robustness on Unitree G1"></a><br>
      <strong>3. Sim-to-Real Disturbance &amp; Balance Robustness</strong><br><sub>Closed-loop push recovery and foot-contact stability transferred from MuJoCo/SONIC to physical G1</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_teleop_sonic_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_teleop_sonic.gif" width="100%" alt="50 Hz SONIC Whole-Body Tracking"></a><br>
      <strong>4. 50 Hz SONIC Whole-Body Tracking</strong><br><sub>Low-latency whole-body reference tracking with continuous URDF joint-limit safety gating</sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_stage_choreo_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_stage_choreo.gif" width="62%" alt="Multi-G1 Formation and Synchronized Stage Choreography"></a><br>
      <strong>5. Multi-G1 Parametric Formation &amp; Synchronized Execution</strong><br><sub>Beat-locked neural seam playback with continuous <code>&gt;= 0.45 m</code> inter-robot spacing enforcement</sub>
    </td>
  </tr>
</table>

---

## Release Roadmap

| Component | Status | Scope |
| :--- | :---: | :--- |
| **System Architecture, `perf_program/v1` &amp; `seam_contract/v1` Specs** | **Available (This Repo)** | Public methodology, safety invariants, and hardware verification protocol |
| **Open-Source Supporting Utilities (Pure Python stdlib)** | **Live Now** | [`humanoid-motion-retarget-cluster`](https://github.com/guma-robots/humanoid-motion-retarget-cluster) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench) · [`unitree-sonic-quest3-teleop`](https://github.com/guma-robots/unitree-sonic-quest3-teleop) |
| **Offline Seam Certification Benchmark &amp; Evaluation Clips** | **Coming Soon** | Reproducible seam-verdict test suite and anonymized tracking residuals |
| **MotionBricks M1 Seam-Bridge Interface Schema** | **Coming Soon** | Standardized client protocol specification for research evaluation |
| **Core Orchestrator Engine &amp; Trained Tracking Policies** | **Closed / Research &amp; Enterprise License** | Not distributed as raw source or model weights |

---

## Citation

If you reference the GUMA Motion Studio architecture, seam certification contract, or humanoid fleet safety invariants in your research or engineering work, please cite:

```bibtex
@misc{guma2026motionstudio,
  title        = {GUMA Motion Studio: Multi-Scenario Whole-Body Motion Orchestration, Neural Seam Stitching, and 50Hz Physics Anti-Jitter Repair for Humanoid Fleets},
  author       = {GUMA Robots Systems Engineering Team},
  year         = {2026},
  howpublished = {\url{https://github.com/guma-robots/guma-motion-studio}},
  note         = {System architecture specification and hardware verification suite for Unitree G1 (29-DoF)}
}
```

---

## License & Maintainer

Documentation and public specifications in this repository are released under [Apache-2.0](LICENSE).  
Maintained by [GUMA Robots](https://www.lllrobots.com/en/motion-studio.html).
