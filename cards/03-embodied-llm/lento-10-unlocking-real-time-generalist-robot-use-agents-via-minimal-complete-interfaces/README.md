# Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces

> 📄 [论文原文](https://arxiv.org/abs/2612.18627) · 💻 [代码](https://github.com/RLinf/RPent) · 📝 [深度阅读](reading-notes.md) · 🌐 [中文翻译](translation.md)
>
> Tsinghua University / Striding AI（正行创新）/ Infinigence（无问芯穹）/ Zhongguancun Academy，共 32 位作者
> **arXiv 技术报告，2026-12-14**（cs.RO；预印本，未经同行评审）
> 领域标签: #robot-use-agent #agent-robot-interface #minimal-complete-ari #real-time-control #sim-to-real #system2
> 首次笔记: @CGmoke | 最后更新: 2026-12-15

---

## 🔗 资源链接

| 类型 | 链接 |
|------|------|
| 论文原文 | [arXiv:2612.18627](https://arxiv.org/abs/2612.18627) |
| PDF | [完整技术报告](https://arxiv.org/pdf/2612.18627) |
| 代码（Lento 1.0） | [RLinf/RPent](https://github.com/RLinf/RPent) |
| 推理基础设施 | [RLinf/RUAInfer](https://github.com/RLinf/RUAInfer) |
| 云边协同组件 | [RLinf/RLark](https://github.com/RLinf/RLark) |
| 项目主页 | [lento-1.github.io](https://lento-1.github.io) |
| 成员实现代码 | 暂无 |

---

## 🎯 一句话概括

不去堆模型规模、不加 RL、不写真机数据，而是把「大模型与机器人之间的**交互接口**」当作可优化的自变量：作者提出 **Agent-Robot Interface（ARI）**，从近似偏差 vs 有限数据学习方差的权衡推出接口复杂度的**倒 U 型规律**，落到只含 5 个原语的**最小完备接口（Min ARI）**上，用 6,584 条纯仿真闭环轨迹 SFT 出一个无显式 CoT 的 27B 开源 RUA，再配 RUAInfer 把真机单步决策压到 **0.89 秒**——同一份权重零样本部署到 Franka / ARX X5 / YAM 三款异构机器人。

---

## 📑 内容导航

| 模块 | 说明 | 文件 |
|------|------|------|
| 📝 深度阅读 | 倒 U 型规律拆解、三组消融、批判与个人收获 | [reading-notes.md](reading-notes.md) |
| 🌐 论文翻译 | 原文摘要（英文保留）+ §1–§7 正文中译 + 附录要点（不含参考文献与图片） | [translation.md](translation.md) |

---

## 📊 关键数据速览

以下均为论文报告值，**未自行复现**；备注列标注来源表/图/章节。

| 指标 | 数值 | 来源与说明 |
|------|------|------|
| 基座 / 参数量 | Qwen3.8-27B VLM，冻结 ViT + LoRA | §4.2、附录 11 |
| 训练数据 | **6,584 条**纯仿真闭环交互轨迹（LIBERO / RoboTwin / RoboCasa / RoboPainter 四源），无 RL、无真机示教 | §4.1、附录 9 |
| 接口 | Min ARI $\mathcal{I}^{\star}$，5 个核心原语：`ground` / `move_pose` / `move_delta` / `set_gripper` / `finish` | §2.1、图 4、附录 10 |
| 三大核心能力 | 语义-空间定位、3D 相对运动、闭环自纠错 | §2.2 |
| 仿真总览 | 8 大基准 / **10 个划分**（4 已见 + 6 零样本未见），3 seeds | §3.1、表 1 |
| 十项总均分 | Base Qwen **7.04% → Lento 52.44%**，逼近 GPT-6 Astra **54.40%** | 表 1 |
| 已见均分 | **56.90%**，反超 GPT-6 Astra 53.78%；LIBERO 84.87 vs 80.00，RoboTwin 64.00 vs 54.00 | 表 1、§3.1 |
| 未见零样本均分 | 49.47% vs GPT-6 Astra 54.82%；RoboPainter-Unseen 31.82 vs 20.94 | 表 1 |
| 能力诊断（表 2） | 目标定位准确率 21.07→**60.31%**（Astra 78.83）；纯相对运动成功率 0.79→**39.35%**（51.21）；救回成功率 10.28→**46.55%**（47.31） | 表 2、§3.2 |
| 消融①语义查询 | 直接回归像素 29.46% → 语义查询 + MolmoPoint **51.00%** | 表 4 第 1 组 |
| 消融②接口复杂度 | Qwen SFT 自由编程 24.45% → Min ARI **51.00%**；GPT-6 Astra 76.92% → 74.81%（几乎无损） | 表 4 第 2 组 |
| 消融③闭环数据 | 离线编译示范 14.08%、GPT-6 Astra 单轮开环 35.47% → 闭环轨迹 SFT **51.00%** | 表 4 第 3 组 |
| 倒 U 曲线 | 自由编程 63.5% → Min ARI 61.3% → 去 `move_pose` 41.2% → 关多轮反馈 18.1%（GPT-6 Astra 零样本加权） | 图 2、图 3a、§2.1 |
| Franka 真机（4×10 轮） | 平均 **82.5%** vs Base Qwen 30.0%（+52.5pp），GPT-6 Astra 97.5%；多物体 10/10 | 表 3、§3.4 |
| 单步时延 | **0.89 s**（不含网络抖动，中位 0.97 s）vs Astra 11.10 s（**12.5×**）；整集 70.8 s vs 165.9 s（2.3×） | 表 3、§3.4 |
| 仿真动作间隔 | 单卡 B300 **0.57 s** vs 原生 vLLM 5.81 s（10.3×）vs Astra 10.25 s（18.1×） | 图 12、§5.1.3 |
| 云边重叠 | 停稳后等待 1,380 ms → **97 ms**（14.2×） | 表 7、§5.2 |
| 运动中监控 | Observer 检查 172.4 ms（仿真）/ 416.8 ms（真机），98%+ 算力藏在机械臂运动里 | §5.1.1、表 16 |
| 动态基准 | LIBERO-Dynamic 40 任务：PEAR-27B 36.7%、Astra 41.3%、Lento+RUAInfer 44.2%、加 Observer **49.2%**；整集 1,336.2 s → 194.9 s | 表 5、§5.1.1 |
| 通用能力保留 | 冻结 ViT + LoRA，标准思考模式下 RealWorldQA / ERQA / MMMU-Pro 几乎无损，AIME 2026 仍 **93.96%** | §3.3、图 8 |
| 零样本开放任务 | 同一权重在 3 款真机完成 **11 项**未见任务（白板临摹《戴珍珠耳环的少女》、解方程、4×4 实体数独、手势指令、弹琴、擦污渍、键盘打字等） | 图 10、§3.4、附录 14 |

---

## 💬 讨论与备注

- **这篇把「接口」从工程胶水提升为可研究的自变量。** 软件智能体领域早有 ACI（Agent-Computer Interface，SWE-agent）的共识：模型与环境的交互方式本身决定效能。Lento 把它搬到物理世界，并用近似-估计分解给出可证伪的预测——接口太窄是**近似偏差**，太宽是**有限数据学习方差**，所以必然出现倒 U 型。这比「我们又设计了一套 harness」高一个层次。
- **最有说服力的是「同一接口、不同模型」与「同一监督、不同接口」两组对照。** 固定 $\mathcal{I}^{\star}$ 后，Base Qwen 只有 3.3% 而 Astra 有 61.3%，把差距干净地隔离到模型侧三项能力；反过来把同样的 LIBERO 数据换成自由编程，紧凑模型从 51.00% 掉到 24.45%，而 Astra 只从 74.81% 到 76.92%——**接口复杂度对小模型是毒药，对大模型几乎无感**。这条结论对「用开源小模型做具身」的路线极有指导性。
- **「数据质量 > 数据数量」在闭环监督上给出了硬证据**：5,139 条无错离线示范编译成同样原语，四项均分只有 14.08%；约三分之一规模、但保留真实报错与恢复分支的闭环轨迹，直接拉到 51.00%。仓库里 PEAR/RURL（11-sim-to-real）与 SayDo（12-safety）分别从「仿真训练」和「闭环评测」两侧呼应了这一点。
- **实时性不是「解码更快」而是系统级协同。** 0.89 s 来自三件事叠加：无 CoT 的短规范 Python cell（中位约 80 token）、前缀 KV 缓存 + 可替换 live tail（最高 70% 命中）、以及把上传/感知藏进机械臂减速段的 pre-settling overlap。单看模型 FLOPs 永远解释不了 12.5× 的差距。
- **与仓库已有卡片的关系**：03 方向此前三张（RT-2 / OpenVLA / EgoX）全是 System 1 式端到端 VLA，直接把像素映射到本体相关动作；Lento 是 **System 2 式 RUA**，用语义级原语 + 结构化执行回执做高层闭环。作者 §2.2 明确把「端到端 VLA 记忆训练轨迹、布局一变就崩」作为对照面，两派正好互为参照。

---

> 💡 **快速使用指南**
> - 想看倒 U 型规律怎么推出来、5 个原语是什么？看「深度阅读」第 2 节
> - 想看哪三组消融支撑了结论？看第 3 节与上方关键数据表
> - 想看它做不到什么（灵巧手、柔性物、力控装配）？看第 4 节批判性思考
