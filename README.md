# 🤖 具身智能与大模型论文整理

> 基于 CEAI 2025 "具身智能十五大重点方向"，系统整理具身智能领域核心论文；另设「大模型基础」方向收录 LLM 经典论文
> 每篇论文 = 速览卡 + 深度阅读 + 翻译，多维度深度拆解

---

## 🎴 每篇论文包含什么

| 模块 | 文件 | 说明 |
|------|------|------|
| 速览卡 | README.md | 论文基本信息 + 关键数据 + 导航 |
| 深度阅读 | reading-notes.md | 精读 + 个人理解 |
| 论文翻译 | translation.md | 全文中文翻译 |
| 代码 | 外部链接 | 官方代码或成员自实现代码 |

---

## 📋 十六大方向

按 16 个方向组织：00 为大模型基础（LLM），01–15 为具身智能十五大方向。每个方向预留 3 篇代表性经典论文的索引位，作为入门与贡献参考。

---

### 00 · 大模型基础（LLM Fundamentals）

> 不限于具身场景的大模型经典论文，作为具身智能各方向的公共基础。详细索引见 [cards/00-llm](cards/00-llm)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [Language Models are Few-Shot Learners](cards/00-llm/language-models-are-few-shot-learners/) | NeurIPS 2020 | [📄 原文](https://arxiv.org/abs/2005.14165) | [📝 深度阅读](cards/00-llm/language-models-are-few-shot-learners/reading-notes.md) | [🌐 翻译](cards/00-llm/language-models-are-few-shot-learners/translation.md) | [💻 代码](https://github.com/openai/gpt-3) |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 01 · 多模态具身感知

> 让机器人看得见、摸得着、听得清：多感官信息的获取与融合

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [cosmos-reason1](cards/01-perception/cosmos-reason1) | NeurIPS 2025 | [📄原文](https://arxiv.org/abs/2503.15558) | [📝深度阅读 ](cards/01-perception/cosmos-reason1/reading-notes.md) | [🌐翻译 ](cards/01-perception/cosmos-reason1/translation.md) | [💻代码](https://github.com/nvidia-cosmos/cosmos-reason1) |
| [MEIA](cards/01-perception/meia-multimodal-embodied-perception-and-interaction-in-unknown-environments/README.md) | arXiv 2024 | [📄 原文](https://arxiv.org/abs/2402.00290) | [📝 深度阅读](cards/01-perception/meia-multimodal-embodied-perception-and-interaction-in-unknown-environments/reading-notes.md) | [🌐 翻译](cards/01-perception/meia-multimodal-embodied-perception-and-interaction-in-unknown-environments/translation.md) | - |
| _待补充_ | - | - | - | - | - |

---

### 02 · 具身自主学习

> 机器人如何自我探索、持续学习与进化。详细索引见 [cards/02-autonomous-learning](cards/02-autonomous-learning)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [Self-Improving Embodied Foundation Models](cards/02-autonomous-learning/self-improving-embodied-foundation-models/) | NeurIPS 2025 | [📄 原文](https://arxiv.org/abs/2509.15155) | [📝 深度阅读](cards/02-autonomous-learning/self-improving-embodied-foundation-models/reading-notes.md) | [🌐 翻译](cards/02-autonomous-learning/self-improving-embodied-foundation-models/translation.md) | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 03 · 具身大模型

> 大模型驱动的具身智能：VLA、多模态大模型与工具学习。详细索引见 [cards/03-embodied-llm](cards/03-embodied-llm)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [RT-2](cards/03-embodied-llm/rt-2/) | CoRL 2023 | [📄 原文](https://arxiv.org/abs/2307.15818) | [📝 深度阅读](cards/03-embodied-llm/rt-2/reading-notes.md) | [🌐 翻译](cards/03-embodied-llm/rt-2/translation.md) | - |
| [OpenVLA](cards/03-embodied-llm/openvla/) | CoRL 2024 | [📄 原文](https://arxiv.org/abs/2406.09246) | [📝 深度阅读](cards/03-embodied-llm/openvla/reading-notes.md) | [🌐 翻译](cards/03-embodied-llm/openvla/translation.md) | [💻 代码](https://github.com/openvla/openvla) |
| [EgoX: Egocentric Cross-Embodiment Manipulation with Embodiment Dreaming](cards/03-embodied-llm/egox-egocentric-cross-embodiment-manipulation-with-embodiment-dreaming/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.16728) | [📝 深度阅读](cards/03-embodied-llm/egox-egocentric-cross-embodiment-manipulation-with-embodiment-dreaming/reading-notes.md) | [🌐 翻译](cards/03-embodied-llm/egox-egocentric-cross-embodiment-manipulation-with-embodiment-dreaming/translation.md) | - |
| [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](cards/03-embodied-llm/lento-10-unlocking-real-time-generalist-robot-use-agents-via-minimal-complete-interfaces/) | arXiv 技术报告 2026-12-14 | [📄 原文](https://arxiv.org/abs/2612.18627) | [📝 深度阅读](cards/03-embodied-llm/lento-10-unlocking-real-time-generalist-robot-use-agents-via-minimal-complete-interfaces/reading-notes.md) | [🌐 翻译](cards/03-embodied-llm/lento-10-unlocking-real-time-generalist-robot-use-agents-via-minimal-complete-interfaces/translation.md) | [💻 代码](https://github.com/RLinf/RPent) |
| [RoLT: Robot Learning with Text](cards/03-embodied-llm/rolt-robot-learning-with-text/) | arXiv 技术报告，2026-12-18 | [📄 原文](https://arxiv.org/abs/2612.30082) | [📝 深度阅读](cards/03-embodied-llm/rolt-robot-learning-with-text/reading-notes.md) | [🌐 翻译](cards/03-embodied-llm/rolt-robot-learning-with-text/translation.md) | [💻 代码](https://github.com/facebookresearch/RoLTDemo) |

---

### 04 · 具身世界模型构建

> 让机器人理解物理世界的运行规律。详细索引见 [cards/04-world-model](cards/04-world-model)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [A Comprehensive Survey on World Models for Embodied AI](cards/04-world-model/a-comprehensive-survey-on-world-models-for-embodied-ai/) | arXiv 2025 | [📄 原文](https://arxiv.org/abs/2510.16732) | [📝 深度阅读](cards/04-world-model/a-comprehensive-survey-on-world-models-for-embodied-ai/reading-notes.md) | [🌐 翻译](cards/04-world-model/a-comprehensive-survey-on-world-models-for-embodied-ai/translation.md) | [💻 代码](https://github.com/Li-Zn-H/AwesomeWorldModels) |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 05 · 具身操作

> 机器人手眼协调，完成抓取、操作与装配。详细索引见 [cards/05-manipulation](cards/05-manipulation)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [Learning to Grasp the Ungraspable with Emergent Extrinsic Dexterity](cards/05-manipulation/learning-to-grasp-the-ungraspable/) | CoRL 2022 | [📄 原文](https://arxiv.org/abs/2211.01500) | [📝 深度阅读](cards/05-manipulation/learning-to-grasp-the-ungraspable/reading-notes.md) | [🌐 翻译](cards/05-manipulation/learning-to-grasp-the-ungraspable/translation.md) | [💻 代码](https://github.com/rail-berkeley/rlkit) |
| [Force2Act: A Force-Aware Visuomotor Policy for Generalizable Compliant Robot Manipulation](cards/05-manipulation/force2act-a-force-aware-visuomotor-policy-for-generalizable-compliant-robot-manipulation/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.29208) | [📝 深度阅读](cards/05-manipulation/force2act-a-force-aware-visuomotor-policy-for-generalizable-compliant-robot-manipulation/reading-notes.md) | [🌐 翻译](cards/05-manipulation/force2act-a-force-aware-visuomotor-policy-for-generalizable-compliant-robot-manipulation/translation.md) | [💻 代码](https://github.com/MAGICLAB-NUS/Force2Act) |
| _待补充_ | - | - | - | - | - |

---

### 06 · 具身导航与路径规划

> 机器人在环境中的定位、建图与移动。详细索引见 [cards/06-navigation](cards/06-navigation)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [ScaleNav](cards/06-navigation/scale-nav/) | arXiv 2026 | [论文原文](https://arxiv.org/abs/2610.25690) | [阅读笔记](cards/06-navigation/scale-nav/reading-notes.md) | [中文翻译](cards/06-navigation/scale-nav/translation.md) | [代码](https://github.com/MachEmbodied/ScaleNav) |
| [ROAM: Bridging Vision-Language Reasoning and Learned Control for Legged Navigation in the Wild](cards/06-navigation/roam-bridging-vision-language-reasoning-and-learned-control-for-legged-navigation-in-the-wild/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.25215) | [📝 深度阅读](cards/06-navigation/roam-bridging-vision-language-reasoning-and-learned-control-for-legged-navigation-in-the-wild/reading-notes.md) | [🌐 翻译](cards/06-navigation/roam-bridging-vision-language-reasoning-and-learned-control-for-legged-navigation-in-the-wild/translation.md) | [💻 代码](https://github.com/leggedrobotics/roam) |
| _待补充_ | - | - | - | - | - |

---

### 07 · 具身人机协同

> 人与机器人的协作、意图理解与共享控制。详细索引见 [cards/07-human-robot-collab](cards/07-human-robot-collab)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 08 · 群体具身智能

> 多机器人与集群的协同行为与涌现。详细索引见 [cards/08-swarm-intelligence](cards/08-swarm-intelligence)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [EgoSwarm: Learning Decentralized Robot Swarm Intelligence from Human Swarm Demonstrations](cards/08-swarm-intelligence/egoswarm/) | arXiv 2026 | [📄 原文](https://arxiv.org/abs/2611.20100) | [📝 深度阅读](cards/08-swarm-intelligence/egoswarm/reading-notes.md) | [🌐 翻译](cards/08-swarm-intelligence/egoswarm/translation.md) | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 09 · 具身知识推理

> 常识、因果与符号推理能力。详细索引见 [cards/09-knowledge-reasoning](cards/09-knowledge-reasoning)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [Grounded in Imagination: Belief-Guided Embodied Task Planning in Uncertain, Dynamic Environments](cards/09-knowledge-reasoning/grounded-in-imagination-belief-guided-embodied-task-planning-in-uncertain-dynamic-environments/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.37955) | [📝 深度阅读](cards/09-knowledge-reasoning/grounded-in-imagination-belief-guided-embodied-task-planning-in-uncertain-dynamic-environments/reading-notes.md) | [🌐 翻译](cards/09-knowledge-reasoning/grounded-in-imagination-belief-guided-embodied-task-planning-in-uncertain-dynamic-environments/translation.md) | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 10 · 具身智能仿真平台

> 仿真器、数据集与评测基准。详细索引见 [cards/10-simulation-platform](cards/10-simulation-platform)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 11 · Sim-to-Real 迁移与泛化

> 从仿真到真实世界的迁移与泛化。详细索引见 [cards/11-sim-to-real](cards/11-sim-to-real)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [SimVLA: Zero-Shot Sim-to-Real VLA Learning for Mobile Manipulation](cards/11-sim-to-real/simvla/) | arXiv 2026 | [📄 原文](https://arxiv.org/abs/2610.11248) | [📝 深度阅读](cards/11-sim-to-real/simvla/reading-notes.md) | [🌐 翻译](cards/11-sim-to-real/simvla/translation.md) | [💻 代码](https://github.com/kyounginbaik/SimVLA) |
| [Zero-Shot VLA Adaptation with Retrieved Guidance](cards/11-sim-to-real/vla-adaptation/zero-shot-vla-adaptation-with-retrieved-guidance/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.10894) | [📝 深度阅读](cards/11-sim-to-real/vla-adaptation/zero-shot-vla-adaptation-with-retrieved-guidance/reading-notes.md) | [🌐 翻译](cards/11-sim-to-real/vla-adaptation/zero-shot-vla-adaptation-with-retrieved-guidance/translation.md) | - |
| [Training Reasoning Models in Simulation to Natively Use Real Robots](cards/11-sim-to-real/training-reasoning-models-in-simulation-to-natively-use-real-robots/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.18562) | [📝 深度阅读](cards/11-sim-to-real/training-reasoning-models-in-simulation-to-natively-use-real-robots/reading-notes.md) | [🌐 翻译](cards/11-sim-to-real/training-reasoning-models-in-simulation-to-natively-use-real-robots/translation.md) | [💻 代码](https://github.com/mit-han-lab/pear) |

---

### 12 · 具身智能安全

> 安全约束、鲁棒性与可信 AI。详细索引见 [cards/12-safety](cards/12-safety)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control](cards/12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.30957) | [📝 深度阅读](cards/12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/reading-notes.md) | [🌐 翻译](cards/12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/translation.md) | [💻 代码](https://github.com/Convergent-Robotics/saydo) |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 13 · 具身对话与交互

> 自然语言驱动的多模态人机交互。详细索引见 [cards/13-dialogue-interaction](cards/13-dialogue-interaction)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution](cards/13-dialogue-interaction/linkagent-10-bridging-continuous-human-robot-interaction-and-long-horizon-embodied-task-execution/) | arXiv 技术报告 2026-12-14 | [📄 原文](https://arxiv.org/abs/2612.22771) | [📝 深度阅读](cards/13-dialogue-interaction/linkagent-10-bridging-continuous-human-robot-interaction-and-long-horizon-embodied-task-execution/reading-notes.md) | [🌐 翻译](cards/13-dialogue-interaction/linkagent-10-bridging-continuous-human-robot-interaction-and-long-horizon-embodied-task-execution/translation.md) | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

### 14 · 具身强化学习与自适应控制

> 通过强化学习获得运动与控制能力。详细索引见 [cards/14-rl-adaptive-control](cards/14-rl-adaptive-control)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [RoboStriker](cards/14-rl-adaptive-control/robostriker/) | arXiv 2026 | [📄 原文](https://arxiv.org/abs/2608.16195) | [📝 深度阅读](cards/14-rl-adaptive-control/robostriker/reading-notes.md) | [🌐 翻译](cards/14-rl-adaptive-control/robostriker/translation.md) | - |
| [ODE Policy: Robot Learning via Action Dynamics, Not Actions](cards/14-rl-adaptive-control/action-dynamics/ode-policy-robot-learning-via-action-dynamics-not-actions/) | arXiv 预印本 2026 | [📄 原文](https://arxiv.org/abs/2611.01729) | [📝 深度阅读](cards/14-rl-adaptive-control/action-dynamics/ode-policy-robot-learning-via-action-dynamics-not-actions/reading-notes.md) | [🌐 翻译](cards/14-rl-adaptive-control/action-dynamics/ode-policy-robot-learning-via-action-dynamics-not-actions/translation.md) | - |
| _待补充_ | - | - | - | - | - |

---

### 15 · 具身意识与情感

> 情感计算、意识建模与情感交互。详细索引见 [cards/15-consciousness-emotion](cards/15-consciousness-emotion)。

| 论文 | 会议/年份 | 原文 | 深度阅读 | 翻译 | 代码 |
|------|----------|------|---------|------|------|
| [Emo-H2A: Driving a Facial Robot Directly from LLM Hidden States at Token Rate](cards/15-consciousness-emotion/emo-h2a-driving-a-facial-robot-directly-from-llm-hidden-states-at-token-rate/) | arXiv 预印本 2026-11-18 | [📄 原文](https://arxiv.org/abs/2611.23932) | [📝 深度阅读](cards/15-consciousness-emotion/emo-h2a-driving-a-facial-robot-directly-from-llm-hidden-states-at-token-rate/reading-notes.md) | [🌐 翻译](cards/15-consciousness-emotion/emo-h2a-driving-a-facial-robot-directly-from-llm-hidden-states-at-token-rate/translation.md) | - |
| _待补充_ | - | - | - | - | - |
| _待补充_ | - | - | - | - | - |

---

## 🚀 如何贡献

请阅读 [贡献指南](CONTRIBUTING.md)。

快速上手：
1. 选好方向后，用脚本一键建卡（推荐）：

   ```bash
   python scripts/add-paper.py --title "论文标题" --field 03-embodied-llm --paper-url "https://arxiv.org/abs/xxxx.xxxxx"
   ```

2. 填写 **README.md**（速览卡）+ **reading-notes.md**（精读 + 个人理解）
3. 可选补充 **翻译**
4. 提 PR，等待 review

---

> 💡 具身智能十五大方向来源：第二届中国具身智能大会（CEAI 2025）发布的"具身智能十五大重点方向"；大模型基础（00）为仓库自行增设
