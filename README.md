<!-- JIFUBAO_TOP_DESK:START -->
> **Engineer & Buyer Direct Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**3-Field Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio) | CN `400-160-6010` / Pre-Owned `400-110-1606`
> **New Unitree Export & Custom Dev**: [**goomrobot.com Wholesale Quote (EXW-DDP)**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio) | [**Motion Studio 50 Hz Choreography**](https://goomrobot.com/en/motion-studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio) | [**Shanghai Showroom**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio)
> **48-Pt Checked Pre-Owned Unitree**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio) | [**Used Valuation Guide**](https://robotandpet.com/en/guides/used-unitree-g1-go2-b2-valuation.html?utm_source=github&utm_medium=readme_top&utm_campaign=guma-motion-studio)
> **Hardware Boundaries**: Stage choreography runs on **G1 / R1** only (`H1-2 / H2 / H2-X` are research & static display only); standard `B2 / B2-W / Go2-W` are `IP67` weatherproof only (`!= B2-Ex`, Zone 1/2 needs certified `B2-Ex`); `Go2 AIR / PRO` lack low-level `unitree_sdk2` (use `Go2 EDU`).

| Quick Spec | Verified Scope |
|---|---|
| **Stack** | 50 Hz Multi-Robot Choreography, Seam Stitching, Anti-Jitter |
| **Local Check** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

<div align="center">

<h1>Motion Studio</h1>
<h3>Multi-Scenario Whole-Body Motion Orchestration, GUMA Motion Primitive Engine, and 50 Hz Closed-Loop Stabilization for Humanoid Fleets</h3>

<p>
  <strong>🌎 English</strong> | <a href="README_zh.md">🇨🇳 简体中文</a>
</p>

<p>
  <img src="https://img.shields.io/badge/Platform-Unitree_G1_(29--DoF)-0F172A?style=flat-square" alt="Platform Unitree G1 29-DoF">
  <img src="https://img.shields.io/badge/Control_Rate-50_Hz_Closed--Loop-2563EB?style=flat-square" alt="50 Hz Closed-Loop">
  <img src="https://img.shields.io/badge/Motion_Bank-140%2C966_Clips-0D9488?style=flat-square" alt="140,966 Clips">
  <img src="https://img.shields.io/badge/Open_CLI-audit__seam__continuity.py_(18_Tests)-0284C7?style=flat-square" alt="Open CLI 18 Tests">
  <a href="https://www.lllrobots.com/motion-demo/"><img src="https://img.shields.io/badge/Motion_Sandbox-8_Scenes_Live-0D9488?style=flat-square" alt="8-Scene Motion Sandbox Live"></a>
  <a href="https://www.lllrobots.com/studio-demo/"><img src="https://img.shields.io/badge/3D_Studio_Sandbox-No_Login_Live-0284C7?style=flat-square" alt="3D Studio Sandbox Live"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0_(Docs)-475569?style=flat-square" alt="Apache-2.0 Docs"></a>
</p>

<p>
  <a href="#live-choreography-workflow-animations"><strong>Live Workflow Animations</strong></a> ·
  <a href="#open-standard-cli-1-second-seam--anti-jitter-audit"><strong>Quickstart CLI</strong></a> ·
  <a href="#system-architecture"><strong>Architecture</strong></a> ·
  <a href="#method"><strong>Method</strong></a> ·
  <a href="https://www.lllrobots.com/motion-demo/"><strong>8-Scene Motion Sandbox</strong></a> ·
  <a href="https://www.lllrobots.com/studio-demo/"><strong>3D Studio Sandbox</strong></a> ·
  <a href="https://www.lllrobots.com/en/motion-studio.html"><strong>Product Portal</strong></a> ·
  <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio"><strong>Fleet Quote</strong></a> ·
  <a href="#citation"><strong>Citation</strong></a>
</p>

</div>

> **⚡ 1-Line 30-Second Quickstart (`0` Deps)**: `git clone https://github.com/guma-robots/guma-motion-studio.git && cd guma-motion-studio && python3 -IB -m unittest discover -s tests -v`  
> **⭐ Star this repo** to track 50 Hz whole-body orchestration & seam stabilization releases · **💬 [Motion Choreography Q&A](https://github.com/guma-robots/guma-motion-studio/discussions)** · **📦 [G1 Stage Fleet Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)** · **🔍 [48-Pt Used Inspection](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)**

---


<!-- R47_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_fleet_choreography_sync.webp" alt="Motion Studio 50 Hz synchronized Unitree G1 fleet 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_illumina_ciie_show.webp" alt="Unitree G1 live exhibition stage deployment 2026"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/guma-motion-studio.git && cd guma-motion-studio && python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r47&utm_campaign=guma-motion-studio"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R47_2026_VISUAL_HERO:END -->
## Live Choreography Workflow Animations

Test all **8 pre-baked 50 Hz choreography scenarios live without login** in our **[Interactive Motion Studio Sandbox (`https://www.lllrobots.com/motion-demo/`)](https://www.lllrobots.com/motion-demo/)** alongside our 3D spatial showroom sandbox at **[`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)** and full specs at [`https://www.lllrobots.com/en/motion-studio.html`](https://www.lllrobots.com/en/motion-studio.html).

<table>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_01_video_import_ai_extract.webp" width="100%" alt="Video Import and Real-Time AI Motion Extraction"><br>
      <strong>1. Video Import &amp; Real-Time AI Motion Extraction</strong><br>
      <sub>Monocular video ingestion → 29-DoF <code>Unitree G1</code> retargeting pipeline</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_02_prompt_motion_physics.webp" width="100%" alt="Motion Primitive Generation and 50 Hz Physics Sim"><br>
      <strong>2. GUMA Motion Primitive Engine &amp; 50 Hz Physics Sim</strong><br>
      <sub><code>GUMA Physics Pre-Screening Engine</code> closed-loop balance pre-check</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_03_multi_robot_formation.webp" width="100%" alt="4-Robot Formation Choreography and Collision Check"><br>
      <strong>3. 4-Robot Formation Choreography &amp; Collision Gate</strong><br>
      <sub>Parametric multi-robot staging with continuous <code>&gt;= 0.45 m</code> separation</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_04_scifi_timeline_sync.webp" width="100%" alt="Timeline Primitive Stitching and Multi-Robot Sync"><br>
      <strong>4. Timeline Primitive Stitching &amp; Multi-Robot Sync</strong><br>
      <sub>~19 ms direct transition synthesis with synchronized dialogue cues</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_05_live_3g1_stage_show.webp" width="100%" alt="3-G1 Commercial Stage Synchronized Performance"><br>
      <strong>5. 3-G1 Commercial Stage Synchronized Performance</strong><br>
      <sub>Real <code>Unitree G1</code> fleet beat-locked choreography (zero dancing on H2)</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_06_live_1v1_boxing_balance.webp" width="100%" alt="1v1 G1 Boxing High-Dynamic Balance"><br>
      <strong>6. 1v1 G1 Boxing High-Dynamic Balance</strong><br>
      <sub><code>GUMA 50 Hz Whole-Body Stabilization Core</code> disturbance recovery</sub>
    </td>
  </tr>
</table>

---

## System Architecture

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="96%" alt="Motion Studio System Architecture">
  </a><br>
  <sub><em>Figure 1: End-to-end architecture of Motion Studio — from multi-scenario intent/audio ingestion and relational fleet planning through deterministic seam certification, GUMA Motion Primitive Engine neural transition synthesis (~19 ms/seam), and GUMA 50 Hz Whole-Body Stabilization Core / MuJoCo closed-loop physics anti-jitter &amp; balance repair prior to per-robot execution (<a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">Watch 1080p Overview Film · 34 s</a>).</em></sub>
</p>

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

> **Scope & IP Boundary**: `tools/audit_seam_continuity.py` implements only public `perf_program/v1` / `seam_contract/v1` kinematic & safety checks. Proprietary orchestrator binaries, motion retargeting/planning internals, and trained model weights are **not** distributed here.

---

## Abstract

Deploying expressive, dynamic whole-body behaviors on physical bipedal humanoids remains constrained by three coupled systems challenges: multi-scenario orchestration beyond isolated clips, continuous multi-clip stitching across distinct tempos and support stances without velocity spikes, and closed-loop physics feasibility removing kinematic jitter, foot-floor penetration, upper-limb self-collisions, and CoM drift.

**Motion Studio** addresses these bottlenecks through a physics-first authoring and verification architecture targeting the **Unitree G1 (29-DoF)** humanoid platform. Built atop a curated **140,966-clip** motion library and **57,321** tempo-certified phrase segments, the system integrates: (i) an **AI multi-scenario orchestrator** (`perf_program/v1`) supporting **7 scenario formats** and **1–12 synchronized robots** across 5 parametric formations; (ii) a **two-pass certified transition graph + `seam_contract/v1` + `GUMA Motion Primitive Engine`** generating dynamically consistent seams in **`~19 ms/seam`**; and (iii) the **`GUMA 50 Hz Whole-Body Stabilization Core` + `GUMA Physics Pre-Screening Engine` (MuJoCo)** enforcing hard foot-ground, upper-limb self-collision (`ArmGuard`), inter-robot spacing (`>= 0.45 m`), pelvis height (`>= 0.55 m`), and tilt-damping (`>= 60° / 0.3 s`) envelopes prior to hardware execution.

---

## Method

### 1. Multi-Scenario AI Orchestration (`perf_program/v1` · 7 Formats · 1–12× Fleet)
- **7 Integrated Scenario Formats**: Multi-Robot Group Performance & Martial Arts, Adversarial Combat & Duel Sparring (`G1-Boxing`), Narrative Robot Stage Play, Interactive Theater & Role-Play, LRC-Synced Vocal & Expressive Stage, Solo Expressive Presentation / Stand-Up, and Dual-Robot Interactive Dialogue.
- **Structured Multi-Agent Motion Foundation**: **140,966** indexed motion assets across 5 semantic categories; **57,321** phrase segments audited across `0.8× / 1.0× / 1.25×` tempo-retime bands; **1,884** native multi-agent world-coordinate sequences (**6,531** individual tracks).
- **Relational Fleet Planning (`1–12×` Unitree G1)**: Audio/cue decomposition extracts BPM, beat grids, and section energy (`verse`, `chorus`, `bridge`), supporting **`unison`**, **`mirror`**, **`canon`**, and **`pair/chain`** relations across **5 parametric formations** (Line, V-Shape, Diamond, Dual-Row, Arc) with `>= 0.45 m` clearance.

### 2. Deterministic Seam Contract & `GUMA Motion Primitive Engine`
- **Two-Pass Certification Funnel**: Pass 1 audits individual phrases against hardware joint limits and foot-ground constraints; Pass 2 validates directed edges across bounded tempo warping and stance compatibility.
- **Explainable Seam Contract (`seam_contract/v1`)**: Returns `ok` | `ok_with_retime` | `reject`, machine-readable reason codes, and certified tempo-retime ratios before synthesis.
- **Three-Tier Seam Resolution (`edge` → `GUMA Motion Primitive Engine` → `deterministic fallback` + Planner Ban-Loop)**: Pre-certified graph edges execute with zero synthesis; unlinked pairs use a warm resident GPU inference bridge (`~19 ms/seam` at `50 Hz`); any seam failing physics verification triggers deterministic banning and re-planning.

### 3. `GUMA 50 Hz Whole-Body Stabilization Core` & Physics Gate
- **Mandatory 50 Hz Closed-Loop Pass**: Every authored or retargeted sequence executes in closed loop under our 29-DoF whole-body tracking controller and `GUMA Physics Pre-Screening Engine` (MuJoCo) before export.
- **Hard Safety Invariants**: Foot-ground penetration reject, `ArmGuard` upper-limb envelope, pelvis height `>= 0.55 m`, tilt damping `>= 60°` for `0.3 s`, independent E-Stop `<= 0.96 s`, `>= 0.45 m` multi-robot spacing, and strict simulation-only web authoring isolation.

> **Hardware Scope Boundary**: All dynamic stage choreography, Tai Chi, and 1v1 boxing benchmarks documented here execute strictly on **Unitree G1 / G1-Boxing (29-DoF)**. Full-size **Unitree H2 / H2-X** platforms are scoped strictly to R&D bipedal locomotion and non-stage verification (never commercial dancing).

---

## Hardware Demonstrations (1080p MP4)

- **System Overview Film (34 s)**: [`vid_guma_motion_studio_orchestration_en_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4)
- **50 Hz Video-to-Motion Retargeting & Anti-Jitter**: [`vid_motion_studio_retarget_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_motion_studio_retarget_1080p.mp4)
- **Dual-G1 Dynamic Combat & Sparring**: [`vid_g1_battle_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_battle_1080p.mp4)
- **Sim-to-Real Disturbance & Balance Robustness**: [`vid_g1_sim2real_robustness_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_sim2real_robustness_1080p.mp4)
- **Multi-G1 Formation & Synchronized Execution**: [`vid_g1_stage_choreo_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_stage_choreo_1080p.mp4)

---

## Companion Open-Source Repositories (`github.com/guma-robots`)

- [`guma-robots-studio`](https://github.com/guma-robots/guma-robots-studio) · [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) · [`humanoid-motion-retarget-cluster`](https://github.com/guma-robots/humanoid-motion-retarget-cluster) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench)

---

## Citation

```bibtex
@misc{guma2026motionstudio,
  title        = {Motion Studio: Multi-Scenario Whole-Body Motion Orchestration, GUMA Motion Primitive Engine, and 50Hz Closed-Loop Stabilization for Humanoid Fleets},
  author       = {GUMA Robots Systems Engineering Team},
  year         = {2026},
  howpublished = {\url{https://github.com/guma-robots/guma-motion-studio}},
  note         = {v1.1.0 system architecture specification and hardware verification suite for Unitree G1 (29-DoF)}
}
```

---

## License & Maintainer

Documentation and public specifications in this repository are released under [Apache-2.0](LICENSE).  
Maintained by [GUMA Robots](https://www.lllrobots.com/en/motion-studio.html) · Interactive 3D Sandbox: [https://www.lllrobots.com/studio-demo/](https://www.lllrobots.com/studio-demo/).

---

## Companion Open-Source Tools & Online Workbenches

- **Zero-Login Online Workbenches**: [Robots Studio](https://www.lllrobots.com/studio-demo/) · [Motion Studio](https://www.lllrobots.com/motion-demo/) · [DAQ Center](https://www.lllrobots.com/daq-demo/)
- **2026 Answer Hub & Open Tools**: [`lllrobots.com/en/guides/`](https://www.lllrobots.com/en/guides/?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio) (8-Track Q&As) · [`humanoid-daq-audit`](https://github.com/guma-robots/humanoid-daq-audit) (`v1.0.0` Episode QA) · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli) (`v1.0.0` 48-Pt Used Inspection) · [`awesome-unitree-robotics`](https://github.com/guma-robots/awesome-unitree-robotics) (`v1.1.0` Index)
- **Hugging Face Benchmark Datasets**: [`zbr/unitree-sim2real-preflight-bench`](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench) · [`zbr/unitree-2026-tco-roi-benchmark`](https://huggingface.co/datasets/zbr/unitree-2026-tco-roi-benchmark) · [`zbr/humanoid-stage-choreography-bench`](https://huggingface.co/datasets/zbr/humanoid-stage-choreography-bench) · [`zbr/used-embodied-robot-valuation-48pt-bench`](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)
- **Hardware & Fleet Sourcing**: [GUMA Robots Quote (`EXW/FOB/DDP`)](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio) · [JiFuBao (`48-Pt Inspection`)](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)

<!-- GUMA-DOCS-CROSSLINK:BEGIN -->
## Field Troubleshooting & Open-Source Companion Docs

- **G1 EDU SDK2 DDS Timeout & Silent `rt/lowstate` Fixes**: https://guma-robots.github.io/docs/g1-edu-sdk2-dds-timeout/
- **Go2 Wi-Fi/AP vs Wired Ethernet SDK2 Routing Conflicts**: https://guma-robots.github.io/docs/go2-wifi-ap-vs-ethernet-sdk2/
- **ROS 2 & CycloneDDS 6-Trap Error Reference**: https://guma-robots.github.io/docs/cyclonedds-errors/
- **48-Point Pre-Owned Unitree Inspection (`NJ-01..NJ-48`)**: https://guma-robots.github.io/docs/48-point-used-inspection/
- **Interactive Developer Hub**: https://guma-robots.github.io/
- **Hugging Face Sim2Real Preflight Bench**: https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench
- **Hardware Quote / Lab Support**: https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_crosslink&utm_campaign=guma-motion-studio
<!-- GUMA-DOCS-CROSSLINK:END -->
