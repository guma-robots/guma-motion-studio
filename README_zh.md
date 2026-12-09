<div align="center">

<h1>GUMA Motion Studio</h1>
<h3>面向人形机器人集群的多场景全身运动编排、神经接缝拼接与 50 Hz 闭环物理防抖修复引擎</h3>

<p>
  <a href="README.md">🌎 English</a> | <strong>🇨🇳 简体中文</strong>
</p>

<p>
  <img src="https://img.shields.io/badge/Platform-Unitree_G1_(29--DoF)-0F172A?style=flat-square" alt="适配平台 Unitree G1 29-DoF">
  <img src="https://img.shields.io/badge/Control_Rate-50_Hz_Closed--Loop-2563EB?style=flat-square" alt="50 Hz 闭环控制">
  <img src="https://img.shields.io/badge/Motion_Bank-140%2C966_Clips-0D9488?style=flat-square" alt="140,966 动作库">
  <img src="https://img.shields.io/badge/开放工具-audit__seam__continuity.py（18_单测）-0284C7?style=flat-square" alt="开放接缝防抖审计工具">
  <img src="https://img.shields.io/badge/Core_Engine-Coming_Soon-D97706?style=flat-square" alt="核心组件 Coming Soon">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0_(Docs)-475569?style=flat-square" alt="Apache-2.0 文档协议"></a>
</p>

<p>
  <a href="#1-秒运行开放接缝连续性与防抖审计工具零依赖"><strong>1 秒快速验证</strong></a> ·
  <a href="#摘要"><strong>摘要</strong></a> ·
  <a href="#核心方法"><strong>核心方法</strong></a> ·
  <a href="#系统工程对比"><strong>工程对比</strong></a> ·
  <a href="#多场景真机演示"><strong>多场景演示</strong></a> ·
  <a href="#发布路线图"><strong>路线图</strong></a> ·
  <a href="#引用"><strong>引用</strong></a>
</p>

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/gif_guma_motion_studio_orchestration.gif" width="100%" alt="GUMA Motion Studio 多场景编排、神经接缝拼接与 50 Hz 物理防抖实机演示">
  </a>
  <br>
  <sub><em>多机 <code>MotionBricks M1（~19 ms/seam）</code> 编排时间轴、50 Hz <code>SONIC v1.1</code> 闭环物理防抖对比与真实 Unitree G1 单脚太极重心平衡 &mdash; <strong><a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">点击观看完整 1080P 实拍总览片（34 s MP4）</a></strong>。</em></sub>
</p>

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="100%" alt="GUMA Motion Studio 系统架构图">
  </a>
  <br>
  <sub><em>图 1：GUMA Motion Studio 端到端系统架构 —— 从多场景意图/音频解析与集群关系规划，经确定性接缝契约认证与 MotionBricks M1 神经接缝合成（~19 ms/seam），到 50 Hz SONIC v1.1 / MuJoCo 闭环物理防抖与平衡修复后导出分机同步执行。</em></sub>
</p>

</div>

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

> **边界说明**：`tools/audit_seam_continuity.py` 仅实现公开 `perf_program/v1` / `seam_contract/v1` 运动学与安全包络审计，不含任何 `MotionBricks M1` / `SONIC v1.1` 核心商业代码或训练权重。

---

## 摘要

在物理双足人形机器人上部署高动态、强表现力的全身行为，长期受限于三大耦合的系统难题：

1. **突破孤立单片段的多场景编排**：需覆盖格斗对抗、叙事舞台剧、互动剧场、多机队形协作与节奏群演等多种异构场景；
2. **异构动作片段的连续无缝拼接**：在不同节拍、根速度与支撑态之间切换时，消除关节角速度阶跃与姿态跳变；
3. **闭环物理可行性与防抖修复**：消除单目重定向与神经合成引入的高频运动抖动、脚部穿地、上肢自碰撞与质心漂移，使参考轨迹在真实 29-DoF 人形硬件上稳定跟踪。

**GUMA Motion Studio** 面向 **Unitree G1（29-DoF）** 构建了物理优先的全身运动编排与验证体系。依托 **140,966** 条索引动作资产与 **57,321** 个变速认证片段，系统集成：（1）支持 **7 种场景模式** 与 **1–12 台 G1** 5 种参数化队形的 **AI 多场景编排器（`perf_program/v1`）**；（2）**两遍认证过渡图 + `seam_contract/v1` + MotionBricks M1 常驻 GPU 神经接缝桥接（`~19 ms/seam`）**；（3）**8 节点 50 Hz SONIC v1.1 / MuJoCo 闭环物理防抖与平衡修复门控**，在任何轨迹下发至真机前强制执行脚穿地硬拦截、`ArmGuard` 上肢防碰、机间 `>= 0.45 m` 间距、骨盆下界 `>= 0.55 m` 及倾倒阻尼保护（`>= 60° / 0.3 s`）。

> **仓库边界说明**：本仓库公开系统架构、核心方法、安全不变量、工程对比与多场景实机验证；核心商业编排源码与训练权重不在此仓库分发，离线评测基准与接口契约按 [发布路线图](#发布路线图) 逐步开放。

---

## 核心方法

### 1. 多场景 AI 全身编排（`perf_program/v1` · 7 种模式 · 1–12 台集群）

不同于传统孤立单片段回放列表，GUMA Motion Studio 将多机行为编译为结构化多轨时间轴程序（`perf_program/v1`）：

- **7 大集成场景模式**：
  1. **多机群体展演与武术**（太极、节奏齐演、同步队形变换）；
  2. **双机格斗对战**（排除与盖场图调度 + 能量曲线排程）；
  3. **原创机器人舞台剧**（多角色走位、语音对白与肢体表达同步）；
  4. **互动剧场与角色扮演**（观众响应分支状态调度）；
  5. **LRC 歌词同步演唱舞台**（逐句时间轴上肢与站姿对齐）；
  6. **单机表达演讲 / 脱口秀**（语音韵律驱动自然手势合成）；
  7. **双机交互对谈 / 漫才**（轮流视线、手势与站位协同）。
- **多智能体资产底座**：
  - **140,966** 条 5 大语义分类索引动作（仿真与策划池；真机下发逐条过物理门控）；
  - **57,321** 个编舞短语片段，全量通过 **`0.8× / 1.0× / 1.25×`** 变速认证带核验；
  - **1,884** 组原生同世界坐标系多人序列（**6,531** 条成员轨迹），保留真实空间交互关系而非单机轨迹复制。
- **关系型多机规划（`1–12×` Unitree G1）**：
  - 音频/指令拆解 BPM、拍点、小节与段落能量（`verse` / `chorus` / `bridge`）；
  - 支持 **`unison`（齐动）**、**`mirror`（镜像）**、**`canon`（卡农轮动）** 与 **`pair/chain`** 队形关系，映射至 **5 种参数化队形**（一字、V 形、菱形、双排、弧形），全程强制守住 **`>= 0.45 m`** 机间肩宽安全间距。

### 2. 确定性接缝契约与 MotionBricks M1 神经拼接

直接串联原始动作片段会引发剧烈的关节速度突变并导致双足控制器失稳。本系统引入“两遍认证漏斗 + 三层接缝解算”机制：

- **两遍认证漏斗**：
  - *第一遍（片段认证）*：逐条审核单段短语的关节限位、脚穿地硬约束与闭环跟踪残差；
  - *第二遍（过渡边图认证）*：仅在第一遍通过的片段上构建有向过渡图，在有界变速与支撑态兼容约束下认证相邻过渡边。
- **可解释接缝契约（`seam_contract/v1`）**：
  - 在全序列合成前即时评估任意时间轴落点，返回明确裁决（`ok` | `ok_with_retime` | `reject`）、机器可读原因码与认证变速比。
- **三层接缝解算（`edge` → `m1` → `m0s` + 规划层自愈）**：
  1. **`edge`（预认证图边）**：相邻片段存在认证边时直接零合成衔接；
  2. **`m1`（MotionBricks M1 常驻神经桥接）**：无直连边时，由常驻 GPU 推理服务根据前后边界窗口在 **`~19 ms/seam`** 内生成位姿与速度连续的过渡帧（消除 ~15 s 冷启动开销），并重采样至 **50 Hz**；
  3. **`m0s`（确定性安全兜底）+ 规划层禁用重排**：若任一合成接缝未通过下游物理验证，规划器自动禁用该 `(phrase, bar)` 边并重新搜索替代路径。

### 3. 50 Hz 闭环物理防抖与平衡修复

单目视频重定向与神经接缝合成不可避免地引入高频抖动、脚滑、臂躯自碰与质心漂移。GUMA Motion Studio 将物理仿真设为**强制编译关卡**：

- **8 节点 50 Hz MuJoCo + SONIC v1.1 闭环验证**：每条编排或重定向轨迹均在 29-DoF 全身跟踪控制器下以 50 Hz 闭环执行，输出物理可行、防抖平滑的关节轨迹并核验跟踪误差。
- **硬物理与硬件安全不变量**：
  - **脚穿地硬拦截**：存在非物理穿地或严重打滑的片段在认证期确定性拦截；
  - **`ArmGuard` 上肢防碰包络**：全程约束前臂、躯干与头部在高动态摆动中的安全净空；
  - **平衡阻尼与独立急停**：强制骨盆高度 `>= 0.55 m`、真机倾角 `>= 60°` 持续 `0.3 s` 触发阻尼保护，并配备 `<= 0.96 s` 独立急停分支；
  - **多机防碰门控**：逐帧核验 `1–12` 台机器人的成对最小间距 `>= 0.45 m`。
- **Web 编排纯仿真安全隔离**：Web 端禁止直发真机，仅全绿通过物理、接缝与间距门控的节目单可导出时间对齐的分机执行包用于现场局域网同步播放。

---

## 系统工程对比

| 工程维度 | 传统人工关键帧 / 动捕重定向 | 单片段回放体系（如 UniUni 式单段播放） | **GUMA Motion Studio** |
| :--- | :--- | :--- | :--- |
| **场景覆盖** | 逐项目手工脚本；单场耗时数周 | 预置孤立单段动作（行走/招手/固定套路） | **7 种集成场景模式**（`perf_program/v1`：格斗、舞台剧、互动剧场、武术、演唱、对谈、群体展演） |
| **多片段拼接** | DCC 软件（Blender/Maya）手工调曲线 | 片段间硬停归位或固定线性宏 | **两遍认证图 + `seam_contract/v1` + MotionBricks M1 神经桥接（`~19 ms/seam`）** |
| **物理防抖与平衡** | 仅运动学；上真机才暴露失稳 | 依赖静态预调单片段 | **强制 50 Hz SONIC v1.1 / MuJoCo 闭环验证**、脚穿地硬拦截、`ArmGuard`、规划层自动重排 |
| **多机集群调度** | 手工逐台复制偏置 | 单机触发或非同步广播 | **1–12 台宇树 G1** 关系编排（齐动/镜像/卡农）、**5 种队形**、`>= 0.45 m` 防碰门控 |
| **动作资产规模** | 零散实验室目录（数十条） | 固定出厂预设包 | **140,966** 索引动作 · **57,321** 变速认证片段（`0.8×/1.0×/1.25×`）· **1,884** 同世界系多人序列 |
| **安全与隔离边界** | 依赖人工经验 | 基础控制器限位 | Web 纯仿真隔离、骨盆 `>= 0.55 m`、`>= 60°/0.3 s` 倾倒阻尼、`<= 0.96 s` 独立急停 |

<sub><em>硬件范围说明：本文档所述高动态全身编排与多机群演能力均严格验证于 <strong>Unitree G1（29-DoF）</strong> 平台；全尺寸 H2 / H2-X 平台定位为双足科研、静态展陈与定制 SDK 集成。</em></sub>

---

## 多场景真机演示

> 点击下方任意预览动图即可观看完整 **1080P** 真机与物理验证视频。

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_motion_studio_paper.png" width="94%" alt="GUMA Motion Studio 7 场景多机编排与 50 Hz 物理防抖实拍总览">
  </a><br>
  <strong>系统总览片：7 场景多机编排 · MotionBricks M1 无痕拼接（~19 ms/seam）· 50 Hz SONIC v1.1 防抖修复（1080P）</strong><br>
  <sub>端到端闭环物理验证与多场景真机执行实录（<a href="https://www.lllrobots.com/assets/github-media/vid_guma_motion_studio_orchestration_en_1080p.mp4">观看 1080P MP4 · 34 s</a>）</sub>
</p>

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_motion_studio_retarget_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_motion_studio_retarget.gif" width="100%" alt="50 Hz 视频动作重定向与防抖"></a><br>
      <strong>1. 50 Hz 视频动作重定向与防抖修复</strong><br><sub>单目视频输入 → 29-DoF G1 重定向 → 闭环物理防抖校验</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_battle_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_battle.gif" width="100%" alt="双机 G1 动态格斗对战"></a><br>
      <strong>2. 双机 G1 高动态格斗对战</strong><br><sub>强冲击对抗下的实时平衡恢复与上肢自碰撞防护</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_sim2real_robustness_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_sim2real_robustness.gif" width="100%" alt="宇树 G1 Sim2Real 抗干扰稳定性"></a><br>
      <strong>3. Sim-to-Real 物理抗扰动与落足稳定性</strong><br><sub>MuJoCo/SONIC 闭环抗推策略稳定迁移至宇树 G1 真机</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_teleop_sonic_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_teleop_sonic.gif" width="100%" alt="50 Hz SONIC 全身跟踪"></a><br>
      <strong>4. 50 Hz SONIC 全身实时跟踪</strong><br><sub>低延迟全身参考跟踪与连续 URDF 关节限位门控</sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_stage_choreo_1080p.mp4"><img src="https://www.lllrobots.com/assets/github-media/gif_g1_stage_choreo.gif" width="62%" alt="多机 G1 参数化队形与同步编排"></a><br>
      <strong>5. 多机 G1 参数化队形与节拍同步执行</strong><br><sub>神经接缝无缝衔接 + 全程 <code>&gt;= 0.45 m</code> 机间防碰间距约束</sub>
    </td>
  </tr>
</table>

---

## 发布路线图

| 模块 | 状态 | 范围 |
| :--- | :---: | :--- |
| **系统架构说明、`perf_program/v1` 与 `seam_contract/v1` 规范** | **已公开（本仓）** | 公开方法论、安全不变量与硬件验证协议 |
| **纯 Python 零依赖配套开源工具** | **已上线** | [`humanoid-motion-retarget-cluster`](https://github.com/guma-robots/humanoid-motion-retarget-cluster) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench) · [`unitree-sonic-quest3-teleop`](https://github.com/guma-robots/unitree-sonic-quest3-teleop) |
| **离线接缝认证评测基准与匿名样例集** | **Coming Soon** | 可复现接缝裁决测试集与跟踪残差指标 |
| **MotionBricks M1 接缝桥接接口协议** | **Coming Soon** | 面向科研评估的标准化客户端协议规范 |
| **核心商业编排引擎与训练权重** | **闭源 / 科研与企业授权** | 不公开核心源码与原始模型权重 |

---

## 引用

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

## 开源协议与维护方

本仓库公开文档与架构规范按 [Apache-2.0](LICENSE) 协议发布。  
Maintained by [GUMA Robots](https://www.lllrobots.com/en/motion-studio.html).
