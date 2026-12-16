<div align="center">

<h1>Motion Studio</h1>
<h3>面向人形机器人集群的多场景全身运动编排、GUMA 自研动作基元无痕拼接引擎与 50 Hz 闭环物理防抖修复系统</h3>

<p>
  <a href="README.md">🌎 English</a> | <strong>🇨🇳 简体中文</strong>
</p>

<p>
  <img src="https://img.shields.io/badge/Platform-Unitree_G1_(29--DoF)-0F172A?style=flat-square" alt="适配平台 Unitree G1 29-DoF">
  <img src="https://img.shields.io/badge/Control_Rate-50_Hz_Closed--Loop-2563EB?style=flat-square" alt="50 Hz 闭环控制">
  <img src="https://img.shields.io/badge/Motion_Bank-140%2C966_Clips-0D9488?style=flat-square" alt="140,966 动作库">
  <img src="https://img.shields.io/badge/开放工具-audit__seam__continuity.py（18_单测）-0284C7?style=flat-square" alt="开放接缝防抖审计工具">
  <a href="https://www.lllrobots.com/motion-demo/"><img src="https://img.shields.io/badge/8场景动作沙盒-免登录直连-0D9488?style=flat-square" alt="8 场景动作沙盒"></a>
  <a href="https://www.lllrobots.com/studio-demo/"><img src="https://img.shields.io/badge/3D空间沙盒-免登录直连-0284C7?style=flat-square" alt="在线 3D 沙盒"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0_(Docs)-475569?style=flat-square" alt="Apache-2.0 文档协议"></a>
</p>

<p>
  <a href="#编舞操作与仿真过程动图实录"><strong>操作过程动图</strong></a> ·
  <a href="#1-秒运行开放接缝连续性与防抖审计工具零依赖"><strong>1 秒快速验证</strong></a> ·
  <a href="#系统架构"><strong>系统架构</strong></a> ·
  <a href="#核心方法"><strong>核心方法</strong></a> ·
  <a href="https://www.lllrobots.com/motion-demo/"><strong>8 场景动作沙盒</strong></a> ·
  <a href="https://www.lllrobots.com/studio-demo/"><strong>3D 空间沙盒</strong></a> ·
  <a href="https://www.lllrobots.com/motion-studio.html"><strong>中文产品页</strong></a> ·
  <a href="https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio"><strong>集群报价咨询</strong></a>
</p>

</div>

> **⚡ 1 行命令 30 秒跑通（零第三方依赖）**：`git clone https://github.com/guma-robots/guma-motion-studio.git && cd guma-motion-studio && python3 -IB -m unittest discover -s tests -v`  
> **⭐ 点击右上角 Star 收藏**追踪 50 Hz 全身编排与物理防抖更新 · **💬 [编舞与防抖问答](https://github.com/guma-robots/guma-motion-studio/discussions)** · **📦 [G1 集群采购与商演合作](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)** · **🔍 [48 项二手验机指南](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)**

---

## 编舞操作与仿真过程动图实录

无需登录即可直接打开 **[8 场景 50 Hz 在线交互预演沙盒 (`https://www.lllrobots.com/motion-demo/`)](https://www.lllrobots.com/motion-demo/)** 实时拖动多机编排时间轴与 29-DoF 物理监控，亦可搭配 **[3D 虚拟空间沙盒 (`https://www.lllrobots.com/studio-demo/`)](https://www.lllrobots.com/studio-demo/)** 与 [中文产品页 (`https://www.lllrobots.com/motion-studio.html`)](https://www.lllrobots.com/motion-studio.html) 一同体验。

<table>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_01_video_import_ai_extract.webp" width="100%" alt="视频导入与 AI 动作实时提取"><br>
      <strong>1. 视频导入与 AI 动作实时提取</strong><br>
      <sub>单目视频输入 → 29-DoF <code>Unitree G1</code> 自动重定向管线</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_02_prompt_motion_physics.webp" width="100%" alt="动作基元生成与 50Hz 物理仿真预演"><br>
      <strong>2. GUMA 自研动作基元与 50Hz 物理仿真预演</strong><br>
      <sub>经由 <code>GUMA 物理防摔预筛引擎</code> 完成闭环平衡预检</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_03_multi_robot_formation.webp" width="100%" alt="四机演唱会 V形菱形阵型与碰撞预检"><br>
      <strong>3. 四机阵型编排与安全间距防碰撞预检</strong><br>
      <sub>5 种参数化队形调度，全程强制 <code>&gt;= 0.45 m</code> 机间安全间距</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_04_scifi_timeline_sync.webp" width="100%" alt="时间轴动作基元拼接与多机台词同步"><br>
      <strong>4. 时间轴动作基元拼接与多机台词同步</strong><br>
      <sub>~19 ms 无痕过渡合成，支持剧情台词与节拍多轨精准同步</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_05_live_3g1_stage_show.webp" width="100%" alt="三台 G1 商业舞台零掉拍同步群舞"><br>
      <strong>5. 三台 G1 商业舞台零掉拍同步群舞</strong><br>
      <sub>100% 宇树 G1 真机同步执行（严禁使用全尺寸 H2 跳舞）</sub>
    </td>
    <td align="center" width="50%">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_ms_06_live_1v1_boxing_balance.webp" width="100%" alt="1v1 G1 擂台拳击全身抗扰动平衡"><br>
      <strong>6. 1v1 G1 擂台拳击全身抗扰动平衡</strong><br>
      <sub><code>GUMA 50Hz 全身实时防抖核</code> 高冲击对抗动态自稳</sub>
    </td>
  </tr>
</table>

---

## 系统架构

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="96%" alt="Motion Studio 系统架构图">
  </a><br>
  <sub><em>图 1：Motion Studio 端到端系统架构 —— 从多场景意图/音频解析与集群关系规划，经确定性接缝契约认证与 GUMA 自研动作基元无痕拼接引擎（~19 ms/seam），到 GUMA 50Hz 全身实时防抖核 / MuJoCo 闭环物理预筛后导出分机同步执行（<a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">观看 1080P 总览片 · 34 s</a>）。</em></sub>
</p>

---

## 1 秒运行开放接缝连续性与防抖审计工具（零依赖）

基于 Python `3.10+` 标准库零依赖运行，按公开 **`perf_program/v1`** 与 **`seam_contract/v1`** 协议对任意 50 Hz 多机动作轨迹 JSON 执行接缝角速度/角加速度跳变检测、三阶加加速度（Jerk RMS）高频防抖评分、骨盆下界（`>= 0.55 m`）、脚穿地硬拦截、倾倒阻尼（`>= 60° / 0.30 s`）及多机机间间距（`>= 0.45 m`）校验：

```bash
git clone https://github.com/guma-robots/guma-motion-studio.git && cd guma-motion-studio

# 1. 审计示例双机 50 Hz 太极轨迹（支持 JSON / Markdown / 离线 HTML 报告）
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json --format markdown
python3 tools/audit_seam_continuity.py examples/sample_perf_program.json --export-html audit_report.html

# 2. 运行全部 18 项连续性与物理安全不变量单元测试
python3 -IB -m unittest discover -s tests -v
```

> **边界说明**：`tools/audit_seam_continuity.py` 仅实现公开 `perf_program/v1` / `seam_contract/v1` 运动学与安全包络审计，不含任何核心商业编排、重定向/规划源码或训练权重。

---

## 摘要

**Motion Studio** 面向 **Unitree G1（29-DoF）** 构建了物理优先的全身运动编排与验证体系。依托 **140,966** 条索引动作资产与 **57,321** 个变速认证片段，系统集成：（1）支持 **7 种场景模式** 与 **1–12 台 G1** 5 种参数化队形的 **AI 多场景编排器（`perf_program/v1`）**；（2）**两遍认证过渡图 + `seam_contract/v1` + `GUMA 自研动作基元无痕拼接引擎`（`~19 ms/seam`）**；（3）**`GUMA 50Hz 全身实时防抖核` + `GUMA 物理防摔预筛引擎`（MuJoCo）**，在任何轨迹下发至真机前强制执行脚穿地硬拦截、`ArmGuard` 上肢防碰、机间 `>= 0.45 m` 间距、骨盆下界 `>= 0.55 m` 及倾倒阻尼保护（`>= 60° / 0.3 s`）。

---

## 核心方法

1. **多场景 AI 全身编排（`perf_program/v1` · 7 种模式 · 1–12 台集群）**：覆盖多机群舞与武术、双机格斗对战（`G1-Boxing`）、舞台剧、互动剧场、歌词同步舞台、单机演讲及双机对谈；支持 `unison`、`mirror`、`canon` 与 `pair/chain` 编队关系及 5 种队形。
2. **确定性接缝契约与 `GUMA 自研动作基元无痕拼接引擎`**：经两遍过渡图认证与 `seam_contract/v1` 即时裁决后，通过常驻 GPU 拼接桥接在 `~19 ms/seam` 内完成连续过渡；任一接缝未过下游物理门控即触发确定性禁用重排。
3. **`GUMA 50Hz 全身实时防抖核`与纯仿真 Web 安全隔离**：Web 端严格锁定纯仿真运行，通过 `GUMA 物理防摔预筛引擎` 逐帧校验并导出时间对齐的分机执行包。

> **硬件范围边界**：全部动态舞台编舞、太极与 1v1 擂台拳击能力均严格运行于 **Unitree G1 / G1-Boxing（29-DoF）**；全尺寸 **Unitree H2 / H2-X** 仅用于双足科研运控与非舞台演示（绝不用于商业跳舞）。

---

## 多场景真机演示（1080P MP4）

- **系统总览片（34 s）**：[`vid_guma_motion_studio_orchestration_en_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4)
- **50 Hz 视频动作重定向与防抖修复**：[`vid_motion_studio_retarget_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_motion_studio_retarget_1080p.mp4)
- **双机 G1 动态格斗对战**：[`vid_g1_battle_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_battle_1080p.mp4)
- **Sim-to-Real 物理抗扰动稳定性**：[`vid_g1_sim2real_robustness_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_sim2real_robustness_1080p.mp4)
- **多机 G1 参数化队形同步执行**：[`vid_g1_stage_choreo_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_g1_stage_choreo_1080p.mp4)

---

## 配套开源工具仓（`github.com/guma-robots`）

[`guma-robots-studio`](https://github.com/guma-robots/guma-robots-studio) · [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) · [`humanoid-motion-retarget-cluster`](https://github.com/guma-robots/humanoid-motion-retarget-cluster) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench)

---

## 引用（Citation）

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

本仓库公开文档与架构规范按 [Apache-2.0](LICENSE) 协议发布。维护方：[GUMA Robots](https://www.lllrobots.com/motion-studio.html) · 在线 3D 沙盒：[https://www.lllrobots.com/studio-demo/](https://www.lllrobots.com/studio-demo/)。

---

## 配套开源生态与免登录在线工作台

- **免登录在线交互工作台**：[Robots Studio](https://www.lllrobots.com/studio-demo/) · [Motion Studio](https://www.lllrobots.com/motion-demo/) · [DAQ Center](https://www.lllrobots.com/daq-demo/)
- **2026 选型问答中心与开源工具**：[`lllrobots.com/guides/`](https://www.lllrobots.com/guides/?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)（8 大赛道全指南） · [`humanoid-daq-audit`](https://github.com/guma-robots/humanoid-daq-audit)（`v1.0.0` 具身数采质检） · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli)（`v1.0.0` 48 项二手验机） · [`awesome-unitree-robotics`](https://github.com/guma-robots/awesome-unitree-robotics)（`v1.1.0` 全栈索引）
- **Hugging Face 开源基准数据集**：[`zbr/unitree-sim2real-preflight-bench`](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench) · [`zbr/unitree-2026-tco-roi-benchmark`](https://huggingface.co/datasets/zbr/unitree-2026-tco-roi-benchmark) · [`zbr/humanoid-stage-choreography-bench`](https://huggingface.co/datasets/zbr/humanoid-stage-choreography-bench) · [`zbr/used-embodied-robot-valuation-48pt-bench`](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)
- **整机采购与维保生态**：[鼓马机器人商务报价 (`EXW/FOB/DDP`)](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio) · [机复宝 JiFuBao (`48 项验机`)](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-motion-studio)
