# 论文翻译：Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces

> 📄 对应论文原文：[Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://arxiv.org/abs/2612.18627)
> 翻译者：@CGmoke
> 最后更新：2026-12-15

---

## 📝 翻译说明

- 翻译范围：**正文全文（§1–§7）中文翻译**，附录以要点形式译出（不含图片、参考文献、作者声明）
- 翻译原则：直译为主，专业术语保留英文；公式与表名沿用原文编号
- 术语表：

| 英文 | 中文 | 备注 |
|------|------|------|
| Robot-Use Agent (RUA) | 机器人使用智能体 | 用 VLM 通过工具/代码指挥机器人的 System 2 路线 |
| Agent-Robot Interface (ARI) | 智能体-机器人接口 | VLM 与硬件之间的动作与反馈层 |
| Minimal-Complete ARI (Min ARI, $\mathcal{I}^{\star}$) | 最小完备接口 | 靠近表达力饱和、偏差与方差平衡的区间 |
| approximation bias | 近似偏差 | 接口表达力不足导致的上限损失 |
| learning variance / estimation error | 学习方差 / 估计误差 | 有限数据下策略类过复杂带来的泛化损失 |
| inverted-U effect | 倒 U 型效应 | 接口复杂度与性能的先升后降关系 |
| primitive | 原语 | 接口暴露的最小动作单元 |
| canonical Python cell | 规范 Python cell | 每轮策略输出的短代码块 |
| structured execution receipt | 结构化执行回执 | 原语执行后返回的状态/结果记录 |
| semantic-spatial grounding | 语义-空间定位 | 把指令与画面映射到物理目标点 |
| 3D relative motion | 3D 相对运动 | 以米/弧度计的 Cartesian 位移 |
| closed-loop self-correction | 闭环自纠错 | 依据回执与观测验证、回退、重试 |
| mid-motion stop | 运动中急停 | 检测到扰动时中止当前动作并立即重规划 |
| prefix context management | 前缀上下文管理 | 缓存 KV 前缀 + 可替换 live tail |
| pre-settling overlap | 预停稳重叠 | 把上传与感知藏进机械臂末段减速 |
| CoT-free | 无显式思维链 | 不做冗长推理，直接输出短代码 |
| embodiment | 本体（形态） | 单臂/双臂/轮式/人形等硬件构型 |

---

## 📖 原文摘要（Original Abstract，保留原文）

> Robot-use agents (RUAs) built on large proprietary vision-language models (VLMs) generalize beyond specialist visuomotor policies, yet remain too slow for real-time physical control. This latency stems from remote API serving, verbose chain-of-thought (CoT) code, and growing visual histories. By contrast, compact open-weight VLMs run far faster, yet lag sharply on physical manipulation. Direct training over unconstrained coding interfaces further obscures what interface structure and capabilities drive generalist control. To address this, we study the action-and-feedback layer between a VLM and robot hardware, termed the Agent-Robot Interface (ARI). By varying the ARI, we uncover a fundamental bias-variance trade-off. Missing primitives or closed-loop feedback cause approximation bias, whereas redundant APIs and unconstrained coding inflate finite-data learning variance. Balancing both terms, we identify an inverted-U effect of ARIs that favors a Minimal-Complete ARI (Min ARI) regime near expressivity saturation. Within this regime, manipulation reduces to core primitives governed by semantic-spatial grounding, 3D relative motion, and closed-loop self-correction. Because these core capabilities generalize across environments and embodiments, centering control on them enables zero-shot transfer to both unseen benchmarks and physical robots. Guided by these findings, we introduce Lento 1.0, an open-weight RUA built on Qwen3.8-27B at a concrete Min ARI via pure-simulation closed-loop trajectory SFT. Trained on roughly 6.6k trajectories without RL or real-robot data, Lento internalizes all three capabilities without explicit CoT over compact structured inputs and outputs. At runtime, we pair Lento with RUAInfer, combining multi-model cloud acceleration and collaborative cloud-edge acceleration to minimize turn-to-turn latency. Across eight simulation benchmarks spanning four seen and six zero-shot unseen splits, six general multimodal benchmarks, and three physical robots, Lento outperforms open-weight RUAs and approaches GPT-6 Astra while preserving general knowledge. In particular, zero-shot physical trials span cluttered manipulation, disturbance recovery, and unseen tasks such as Sudoku. Together, Lento and RUAInfer achieve 0.89 s network-excluded real-world end-to-end latency, over 10× faster than GPT-6 Astra.

## 摘要（中译）

基于大型闭源视觉-语言模型（VLM）构建的机器人使用智能体（RUA），其泛化能力超过专用的视觉运动策略，但对实时物理控制而言仍然太慢。这一延迟来自远程 API 服务、冗长的思维链（CoT）代码生成，以及不断增长的视觉历史。相比之下，紧凑的开源权重 VLM 运行快得多，却在物理操作上明显落后。而在无约束的编程接口上直接训练，又进一步掩盖了「究竟是哪些接口结构与能力驱动了通用控制」这一问题。为此，我们研究 VLM 与机器人硬件之间的动作与反馈层，称之为**智能体-机器人接口（ARI）**。通过改变 ARI，我们揭示了一种根本性的偏差-方差权衡：缺少原语或闭环反馈会造成**近似偏差**，而冗余 API 与无约束编程会放大**有限数据下的学习方差**。平衡两项后，我们发现了 ARI 的**倒 U 型效应**，它偏向于表达力接近饱和处的**最小完备 ARI（Min ARI）**区间。在该区间内，操作被归约为由语义-空间定位、3D 相对运动与闭环自纠错支配的一组核心原语。由于这些核心能力可跨环境与本体迁移，把控制集中到它们之上，就能零样本迁移到未见过的基准与实体机器人。

在这些发现指导下，我们提出 **Lento 1.0**：在一个具体的 Min ARI 上，以纯仿真闭环轨迹 SFT 构建的、基于 Qwen3.8-27B 的开源权重 RUA。仅用约 6.6k 条轨迹、不用 RL 也不用真机数据训练，Lento 在紧凑的结构化输入与输出上、无需显式 CoT 就内化了全部三项能力。运行时我们把 Lento 与 **RUAInfer** 配对，结合多模型云侧加速与云边协同加速来最小化轮次间延迟。在覆盖 4 个已见与 6 个零样本未见划分的 8 个仿真基准、6 个通用多模态基准以及 3 台实体机器人上，Lento 超过开源权重 RUA、逼近 GPT-6 Astra，同时保留通用知识。其中零样本真机试验涵盖杂乱场景操作、扰动恢复以及数独这类未见任务。Lento 与 RUAInfer 共同实现了 **0.89 秒**（不含网络）的真机端到端时延，比 GPT-6 Astra 快 10 倍以上。

---

## 🔑 1 引言 (Introduction)

通用机器人操作需要既能广泛泛化、又能实时行动的策略。专用视觉-语言-动作（VLA）模型在真实硬件上跑得快，但在布局、物体或指令发生偏移时常常失效。相反，基于大型闭源 VLM（如 GPT-6 Astra）构建的 RUA 能遵循开放式指令、可靠地跨环境迁移，却因远程 API 服务、冗长的 CoT 代码生成与不断累积的视觉历史而承受数秒级的轮次延迟。Qwen 这类紧凑开源 VLM 的服务成本低得多，但在物理操作上依然吃力。此外，既有的 SFT 与多轮 RL 管线都在无约束的编程工具箱上训练这些模型，使得「哪些接口结构与能力真正驱动通用控制」始终不清楚。

为此，我们考察连接 VLM 与机器人硬件的动作与反馈层；类比软件智能体中的 Agent-Computer Interface（ACI），我们称之为 **Agent-Robot Interface（ARI）**。沿表达自由度递增的方向扫描 ARI，揭示出一种根本性的偏差-方差权衡（图 2）。在表达力不足的区间，若省略 grounded reaching 这类必要原语或关闭多轮反馈，即便是 GPT-6 Astra 也会因**近似偏差**而急剧退化。扩展接口会消除这一偏差，直到性能进入表达力接近饱和处的 **Minimal-Complete ARI（Min ARI）** 区间。在该区间内我们实例化一个具体的跨本体接口 $\mathcal{I}^{\star}$，简称 Min ARI $\mathcal{I}^{\star}$。越过该区间后，增加冗余 API 与无约束编程带来的天花板增益可以忽略，却会让同一个物理动作对应多种等价代码形式，从而放大紧凑 VLM 在有限数据下的学习方差。两股相反的力量共同产生偏向 Min ARI 区间的倒 U 型效应。

在 $\mathcal{I}^{\star}$ 下，操作被归约为一小部分核心原语，由三项核心能力支配，它们解释了紧凑开源 VLM 为何落后于闭源模型：(1) 语义-空间定位，(2) 3D 相对运动，(3) 闭环自纠错。因为这些核心能力可跨环境与本体泛化，把控制以它们为中心，就能从已见的仿真任务零样本迁移到未见基准与实体机器人。

在这些发现指导下，我们提出 **Lento 1.0**——在该 Min ARI（$\mathcal{I}^{\star}$）上构建的开源权重实时 RUA，报告中简称 Lento。没有冗余 API 与无约束编程，每条训练轨迹都通过规范 Python cell 瞄准这三项核心能力。具体地，我们从开源权重 Qwen3.8-27B VLM 初始化（后训练之前称 Base Qwen），纯在仿真中通过 SFT 训练于约 6.6k 条经过验证、保留真实「失败→恢复」转移的闭环交互轨迹。把监督集中到这些核心能力上，既带来跨未见基准的广泛泛化与零样本物理部署，也保留了预训练的世界知识。

除了聚焦且样本高效的学习，在 $\mathcal{I}^{\star}$ 上运行还解锁了实用的实时部署。按三项核心能力所需，我们定制了 Lento 的输入与输出格式：输入侧每轮只取最新视觉观测、紧凑语义地图与结构化执行回执；输出侧在没有显式 CoT 的情况下只发出短的规范 Python cell，同时保持与未来 RL 和自适应推理的兼容。然而，把短规范 cell 变成实时物理控制仍面临两项运行时要求：动作之间必须最小化「上一次运动结束到下一次运动开始」的间隔延迟；执行过程中还必须对意外的物理扰动迅速反应。因此我们引入 **RUAInfer**，一个开源的具身服务与执行系统，通过两个协同层应对这两项要求：其一，**云侧加速**通过运动中急停、前缀上下文管理与多模型协同加速，联合加快策略生成、运动中的监控与视觉感知；其二，**云边加速**通过预停稳重叠精简机器人-云通信，减少动作间的等待。我们在 RUAInfer 仓库开源多模型推理服务运行时，在 RLark 仓库开源云边重叠运行时。这些机制共同实现了 0.57 秒的仿真动作间隔中位时延与 0.89 秒（不含网络）的真机端到端时延。

我们在 8 个仿真基准（10 个划分）、6 个通用多模态基准与 3 台实体机器人上评估 Lento：它超过开源权重 RUA、以 10 倍以上的加速逼近 GPT-6 Astra。同样重要的是，Lento 把通用 VLM 保留下来的多模态能力带进物理行动，使一个原本无法控制真实硬件的基座模型能够直接在机器人上写白板、完成数独这类未见的世界知识任务。下文概括本次发布要点，完整规格见附录 8 的 Model Card：

- **ARI 的倒 U 型效应**：类比 ACI 定义 ARI，识别出偏向表达力饱和附近 Min ARI 区间的倒 U 型偏差-方差权衡，并以跨本体接口 $\mathcal{I}^{\star}$ 实例化；在该区间内操作归约为语义-空间定位、3D 相对运动与闭环自纠错。
- **$\mathcal{I}^{\star}$ 上能力对齐的纯仿真 SFT**：在 6,584 条精选闭环轨迹上纯仿真训练无 CoT 的 Qwen3.8-27B 策略，不用 RL 也不用真机示教；通过经 MolmoPoint 路由的自然语言语义查询、规范化的相对原语与闭环恢复监督强化三项能力，同时以冻结 ViT + LoRA 保留预训练世界知识。
- **RUAInfer 服务与实时闭环运行时**：以 $\mathcal{I}^{\star}$ 的紧凑语义地图、结构化执行回执与无 CoT 的短规范 Python cell 为指导，RUAInfer 把 policy、Observer、grounding、segmentation 作为共享观测缓冲上的整体来协调，配合会话级中断与 KV 缓存淘汰控制、统一角色发现、经硬件验证的 GPU 共置；结合前缀上下文管理、运动中监控与云边重叠，实现 0.57 秒 / 0.89 秒时延与 10 倍以上加速。
- **广泛泛化与零样本真机部署**：8 个仿真基准（4 已见 + 6 零样本未见划分）、6 个通用多模态基准与 3 个物理平台（单臂 Franka、双臂 ARX X5、双臂 YAM ABC Box）上，Lento 超过开源权重 RUA、逼近 GPT-6 Astra，并处理杂乱操作、扰动恢复、白板书写以及数独、字母块拼写等未见世界知识任务。

---

## 🧠 2 智能体-机器人接口与核心能力 (Agent-Robot Interfaces and Core Capabilities)

在训练紧凑开源策略之前，我们先用 GPT-6 Astra 这类大型闭源 RUA 作探针，确定它们的泛化究竟依赖什么接口结构与模型能力，以及紧凑开源 VLM 差在哪里。类比软件智能体中的 ACI，我们把连接 VLM 策略与物理硬件的动作与反馈层称为 **ARI**。下文通过偏差-方差分解刻画 ARI 的倒 U 型效应，给出 **Minimal-Complete ARI（Min ARI, $\mathcal{I}^{\star}$）** 的规格，并隔离出把紧凑开源 VLM 与 GPT-6 Astra 之类闭源 RUA 区分开的三项核心能力。

### 2.1 倒 U 型效应与最小完备 ARI

RUA 通过 ARI $\mathcal{I}$ 与物理硬件交互，$\mathcal{I}$ 定义核心原语与代码格式，诱导出可实现策略类 $\Pi_{\mathcal{I}}$。令 $J^{\star}$ 为无约束 oracle 策略的任务成功率，$\hat{\pi}_{\mathcal{I},\mathcal{D}}\in\Pi_{\mathcal{I}}$ 为从固定数据集 $\mathcal{D}$（$N=|\mathcal{D}|$ 条交互轨迹）学得的紧凑 VLM 策略。按标准统计学习原理，测试时的次优性可分解为两个相互竞争的项（式 1）：

$$J^{\star}-J(\hat{\pi}_{\mathcal{I},\mathcal{D}})=\underbrace{\Big(J^{\star}-\sup_{\pi\in\Pi_{\mathcal{I}}}J(\pi)\Big)}_{\text{近似偏差}}+\underbrace{\Big(\sup_{\pi\in\Pi_{\mathcal{I}}}J(\pi)-J(\hat{\pi}_{\mathcal{I},\mathcal{D}})\Big)}_{\text{估计误差（学习方差）}\le O(\sqrt{\mathcal{C}(\Pi_{\mathcal{I}})/N})}$$

其中 $\mathcal{C}(\Pi_{\mathcal{I}})$ 度量 $\Pi_{\mathcal{I}}$ 的有效复杂度。形式上，式 (1) 是经典的近似-估计分解；我们直观地称这两项为近似偏差与学习方差。第一项完全由 $\mathcal{I}$ 能表达什么决定，第二项刻画有限数据下的可学习性：在固定的 $N$ 条轨迹预算下，扩大 $\mathcal{C}(\Pi_{\mathcal{I}})$ 会让学习更困难、泛化更差。

在使用工具与代码的 RUA 中，改变式 (1) 里的 ARI $\mathcal{I}$ 会产生跨 ARI 的倒 U 型效应（图 2），把 minimal ACI 的洞见从数字软件环境扩展到物理机器人学。为了给式 (1) 提供实证支撑，我们在 LIBERO-Pro、RoboTwin、RoboCasa 上评测零样本 GPT-6 Astra：以无约束编程下的表现代理 $J^{\star}$，以逐步收缩的 ARI 下的表现代理 $\sup_{\pi\in\Pi_{\mathcal{I}}}J(\pi)$（图 3a，汇总于图 2）。虽然零样本 GPT-6 Astra 并非 $\sup_{\pi\in\Pi_{\mathcal{I}}}J(\pi)$ 的严格理论上界（在分布内 SFT 在特定套件上可以超过它，见 §3.1），但其趋势直接暴露了接口表达力。具体地，从无约束编码的 63.5% 沿接口复杂度轴下行到由五原语接口 $\mathcal{I}^{\star}$ 实例化的 Min ARI 区间的 61.3%，几乎保留了完整的操控天花板，近似偏差极小。继续收缩到 $\mathcal{I}^{\star}$ 以下——去掉 grounded reaching 降到 41.2%、关闭多轮闭环反馈降到 18.1%——就进入近似偏差区间，连前沿模型也崩塌。

反过来，在 $\mathcal{I}^{\star}$ 之上保留冗余 API 与无约束编程，对 GPT-6 Astra 的天花板增益可忽略，却允许同一个物理运动被写成许多不同方式，例如重叠的工具调用、自定义坐标运算或临时的控制循环。把有限监督摊薄到这些互相竞争的代码实现上，会抬高 $\mathcal{C}(\Pi_{\mathcal{I}})$ 并推高紧凑 VLM 的学习方差。沿这一谱系（图 2 底部），既有 RUA 采用了不同 ARI——从直接位姿控制到更丰富的工具箱与编码工作区——反映不同模型规模与训练预算下各异的偏差-方差权衡。由于 ARI 设计跨越原语粒度与反馈 schema 的离散选择，这一 minimal-complete 甜点构成一个**运行区间而非唯一点**。因此我们并不主张 $\mathcal{I}^{\star}$ 在所有通用模型或设定下普遍最优；而是说，对于「从有限 SFT 数据训练紧凑 VLM、并做无 CoT 直接推理」这一设定，在 Min ARI 区间内选择 $\mathcal{I}^{\star}$ 提供了一个兼顾表达力与可学习性、有据可依的实用工作点。

具体地，$\mathcal{I}^{\star}$ 包含 5 个在平行夹爪操作器之间共享的核心原语（图 4 左）：视觉定位（`ground`）、目标到达（`move_pose`）、3D 相对运动（`move_delta`）、夹爪驱动（`set_gripper`）、任务结束（`finish`）。在 `ground` 与 `move_pose` 中，自然语言语义查询由冻结的 pointing model **MolmoPoint** 解析为 3D 坐标（§4.1 详述）。对双臂与轮式移动机器人，$\mathcal{I}^{\star}$ 通过本体扩展把同样的目标到达与相对运动能力绑定到额外自由度上：一个臂选择器、用于同步执行的 `parallel`，以及底座-躯干对应原语（`navigate_to`、`move_base`、`move_torso`），**不新增能力类型**。

在所有支持的平台上，统一的闭环执行 harness 在结构化执行回执之上运行 $\mathcal{I}^{\star}$（图 4 右、附录 10）。每个轮次 $t$，VLM 策略发出一个完全由 $\mathcal{I}^{\star}$ 组成的短规范 Python cell $a_t$，或调用单个原语，或是一段简短的程序化序列（用轻量条件或局部辅助函数）来检查返回的执行回执，例如在串联下一段运动前检查 `r["result"]["status"] == "completed"` 或位姿与夹爪反馈。只要中间运动失败或任务未完成，控制权就在轮次 $t+1$ 回到策略。形式化地，每个 episode 展开为决策轮次序列 $\tau=\{(h_t,a_t)\}_{t=1}^{T}$，轮次 $t$ 的因果输入上下文为（式 2）：

$$h_t=[\ell,\ (a_1,r_1),\dots,(a_{t-1},r_{t-1}),\ s_t,\ o_t^{\mathrm{img}}]$$

其中 $\ell$ 表示任务指令与紧凑 ARI 规格，$\{(a_k,r_k)\}_{k=1}^{t-1}$ 记录先前的 Python cell 及其结构化执行回执，$s_t$ 打包当前机器人本体感知与紧凑语义地图，$o_t^{\mathrm{img}}$ 为当前多视角 RGB 观测。

### 2.2 在 Min ARI 上隔离三项核心能力

固定 $\mathcal{I}^{\star}$ 及其闭环上下文 $h_t$ 后，我们在完全相同的接口下部署 Base Qwen 这类零样本通用 VLM（图 3b）。尽管生成的 $\mathcal{I}^{\star}$ 调用在语法上合法，Base Qwen 的总体成功率只有 **3.3%**，而同一 ARI 下 GPT-6 Astra 为 **61.3%**。严格保持原语词表、因果上下文与结构化执行回执一致，就把这一差距隔离到三项模型侧能力：

**语义-空间定位**：有效操作要求把任务指令与实时视觉观测，链接到机器人下一步应作用的精确空间目标。若没有 grounded reaching（`move_pose`），仅靠增量式 3D 相对位移执行轨迹，即使 `ground` 可用也会降低精度（图 3a 的 Relative-Motion-Only 为 41.2%）。通用 VLM 虽能识别场景中的物体，却难以把视觉识别翻译成物理行动：零样本模型常无法判断当前操作阶段机械臂该移向哪里（哪个物体部位、抓取区域或放置点），或在杂乱与布局偏移下给出不精确的坐标。

**3D 相对运动**：仅靠语义-空间定位无法解决缺少「像素点选捷径」的物理交互，如接触丰富的插入、articulated 拉拽、双臂协同操作、绕障时的移动底盘-躯干重定位。这些行为都要求直接从多视角图像与机器人状态推断出经过标定的 3D 平移、旋转与协同驱动。零样本通用 VLM 的 3D 几何感知很弱，常给出未标定的位移量级、翻转的运动轴，或错位的臂与底座位姿。

**闭环自纠错**：除单步感知与运动预测外，通用 VLM 缺乏内在的闭环验证与自纠错。虽然每个模型收到完全相同的因果上下文 $h_t$ 与结构化执行回执 $r_t$，物理执行仍会因感知噪声、运动学限位与接触打滑而偏离程序意图。有效的 RUA 必须把每次运动都视为暂定的，验证更新后的观测与执行回执是否吻合目标，必要时回退或重试。单轮开环执行即便对 GPT-6 Astra 也会急剧退化（图 3a 的 18.1%），而仅提供多轮闭环反馈并不足以拯救零样本开源 VLM——它们常假定脚本动作已成功，或不做调整地重复失败命令。

通过 $\mathcal{I}^{\star}$ 来分解控制，不只是抑制有限数据学习方差，也支持跨未见仿真基准与实体机器人的零样本迁移。OpenVLA、$\pi_{0.5}$ 这类端到端专用 VLA 把原始像素直接映射到机器人专属的运动命令，往往记住训练轨迹，在物体布局、任务目标或硬件本体偏移时急剧退化。相反，$\mathcal{I}^{\star}$ 下隔离出的三项核心能力可跨环境与本体迁移：语义-空间定位借预训练 2D 视觉表征锚定目标；3D 相对运动从 2D RGB 视图预测以米和弧度计的物理 Cartesian 位移，而不是机器人专属的关节命令；闭环自纠错在线适应结构化执行回执与实时视觉反馈。把监督集中到这一可迁移核心上，使纯在已见仿真任务上训练的策略能直接泛化到未见基准与物理硬件。

---

## 📊 3 Lento 1.0 的性能：泛化与物理部署

基于 §2 的 ARI 分析，我们在 Min ARI $\mathcal{I}^{\star}$ 上训练开源权重 Qwen3.8-27B VLM、采用无 CoT 推理，得到 Lento 1.0。在深入细节之前，先展示其跨仿真、通用多模态基准与实体机器人的端到端能力。评估涵盖 8 个仿真基准的 4 个已见与 6 个零样本未见划分（3 seeds）、6 个通用多模态基准，以及在单臂 Franka、双臂 ARX X5、双臂 YAM ABC Box 上的零样本部署。全程与既有开源权重 SFT / RL RUA、同一 harness 下 $\mathcal{I}^{\star}$ 的零样本 Base Qwen，以及低推理强度、无约束的 GPT-6 Astra 对比。训练与服务方法见 §4、§5，完整协议见附录 12。

### 3.1 仿真基准与零样本泛化

表 1 报告 8 个基准上的总体仿真表现。在同一 harness 下，我们把 $\mathcal{I}^{\star}$ 上的 Lento 与零样本 Base Qwen、无约束 GPT-6 Astra 在单臂、双臂、轮式移动任务上对比，并列出已发表的最佳开源权重 RUA。十个划分上，Lento 把 Base Qwen 从平均 7.04% 提升到 **52.44%**，紧逼无约束 GPT-6 Astra 的 54.40%。

四个已见基准上，Lento 平均 56.90%，高于无约束 GPT-6 Astra 的 53.78%；尤其在 LIBERO 上 84.87% vs 80.00%、双臂 RoboTwin 上 64.00% vs 54.00%、RoboPainter-Seen 上 39.50 vs 25.25 均超过 Astra，轮式移动 RoboCasa-Seen 达 39.21%。与依赖思维链推理或 RL 的既有开源 RUA（PEAR、CaPtain、RoMA、MotorMind、Guava）相比，Lento 以直接的无 CoT 推理在 LIBERO（84.87% vs 74.4%）与扰动版 LIBERO-Pro（76.67% vs 68.6%）上领先。

在分布内之外，Lento 零样本迁移到六个未见划分，平均 49.47%（GPT-6 Astra 54.82%）：LIBERO-Pro 76.67%、VLABench 65.50%、RoboLab 55.50%、RoboColiseum 59.00%；RoboPainter-Unseen 上 31.82 vs 20.94 超过 Astra；RoboCasa-Unseen 上两者都接近地板（8.33% vs 4.17%）。相比之下，既有开源权重 RUA 大多局限于单臂操作，场景或本体一变就大幅退化，未见 RoboLab 最高 39.3%、双臂 RoboTwin 最高 22.6%。把控制以 $\mathcal{I}^{\star}$ 的三项核心能力为中心，使 Lento 能跨未见任务族、仿真器与机器人形态泛化。

### 3.2 与 GPT-6 Astra 的核心能力拆解

任务级分数显示 Lento 在已见与未见套件上都紧追无约束 Astra。为看清增益来源，我们按 §2.2 诊断的三项核心能力拆解。表 2 在三个归一化到 0–100% 的指标上，对比 $\mathcal{I}^{\star}$ 下的零样本 Base Qwen、Lento 与闭源 Astra：

| 模型 | 目标定位准确率 (%) | 纯相对运动成功率 (%) | 救回成功率 (%) |
|---|---|---|---|
| Base Qwen（零样本） | 21.07 | 0.79 | 10.28 |
| **Lento（本文）** | **60.31** | **39.35** | **46.55** |
| GPT-6 Astra | 78.83 | 51.21 | 47.31 |

操作始于在场景中定位正确的物体部位或放置点。第一列「目标定位准确率」衡量在 LIBERO 与 LIBERO-Pro 的抓放套件上，目标定位与后续控制是否成功抓取并抬起被查询物体。零样本 Base Qwen 只有 21.07%，常瞄准不稳定抓取区域或附近干扰物；把自然语言查询路由过 MolmoPoint 后，Lento 总体达 60.31%（LIBERO 62.56%、LIBERO-Pro 58.06%），但仍落后 Astra 的 78.83%，反映抬起阶段更精细的抓取位姿对齐仍有差距。

目标定位之后，接触丰富的对齐、双臂协同与移动导航仍需没有像素点选捷径的、经过标定的 3D 运动。为隔离这一能力，第二列报告跨全部 8 个基准的「纯相对运动成功率」（表 14）：按图 3a 禁用 `move_pose` 但保留 `ground`，所有物理运动都依赖相对原语（`move_delta`、`move_base`、`move_torso`）与夹爪动作。没有 grounded reaching，零样本 Base Qwen 塌到 0.79%，而规范化的 3D 位移监督把 Lento 抬到 39.35%；与 Astra 的 51.21% 仍有明显差距，指向「从 2D 视图出发的基础级 3D 空间感知」是开源模型的主要瓶颈。

不完美的定位与 3D 运动使物理执行错误不可避免，闭环自纠错因此成为决定性能力。第三列报告「救回成功率」，即中间执行失败但策略调整后最终完成任务的 episode 比例（表 15）。零样本 Base Qwen 只在 10.28% 的 episode 中救回，通常忽略失败步骤或重复无效动作；通过监督真实的失败→恢复转移，闭环轨迹 SFT 把 Lento 抬到 46.55%，以直接的无 CoT 推理基本追平 Astra 的 47.31%。综合起来，较强的语义-空间定位与接近持平的闭环自纠错，补偿了残留的单步 3D 运动误差，解释了 Lento 为何在完整任务层面紧逼 Astra。

### 3.3 通用多模态能力保留

为机器人控制微调通用 VLM 有侵蚀其预训练视觉与世界知识的风险。为检查遗忘，图 8 在 Base Qwen 的标准思考模式下，跨 6 个通用基础基准对比 Lento 与 Base Qwen。尽管 Lento 只在无 CoT 的机器人控制轨迹上后训练，重新启用思考模式后仍保留预训练能力：在多模态与空间理解基准 RealWorldQA、ERQA、MMMU-Pro 上几乎无损；在推理、编码与指令跟随套件 IFBench、AIME 2026、LiveCodeBench v6 上保留较强的思考模式推理，AIME 2026 达 93.96%，仅因把机器人控制输出转向无 CoT 规范 Python cell 而略有下降。保留 Base Qwen 的视觉与世界知识、同时获得操作能力，使 Lento 能在真机上处理知识密集型任务，如 §3.4 的实体数独与字母块拼写（图 10）。

### 3.4 实时零样本物理部署

在验证仿真泛化与通用知识保留后，我们把仿真训练的 Lento 直接零样本部署到物理硬件，不使用真机示范或真实世界微调。我们在单臂 Franka 上跨四个各十 episode 的桌面套件做受控定量基准（表 3、图 9），并在双臂 YAM ABC Box 与双臂 ARX X5 上做零样本跨本体 rollout（附录 14）。运行时 Lento 结合前缀上下文管理、运动中监控与 RUAInfer 多模型云服务，云边重叠把观测传输与感知藏在机械臂停稳过程中（§5）。

表 3 在物理 Franka 上、每个任务 10 个 episode，对比 $\mathcal{I}^{\star}$ 下的零样本 Base Qwen、Lento 与无约束 Astra。四个抓放套件分别是：Multi-Object（从周围五个物体中把指定物品放到中央盘子）、Lighting Perturbation（五色光照变化下抓取）、Tablecloth Perturbation（裸木、亚麻、花纹桌布三种工作面）、Instruction Following（两个相同方块与两个彩色盘子之间的关系目标选择与空间放置）。为把策略与感知效率从实验室网络抖动中隔离出来，我们报告每动作「不含网络」的稳态端到端时延，以及包含全部规划、感知与机器人运动的平均 episode 时长。

| 模型 | 多物体 | 光照扰动 | 桌布扰动 | 指令跟随 | 平均 (%) | E2E 时延 (s) | Episode 时长 (s) |
|---|---|---|---|---|---|---|---|
| Base Qwen | 7/10 | 2/10 | 2/10 | 1/10 | 30.0 | 2.53 | 83.4 |
| **Lento（本文）** | **10/10** | **7/10** | **8/10** | **8/10** | **82.5** | **0.89** | **70.8** |
| GPT-6 Astra | 10/10 | 10/10 | 10/10 | 9/10 | 97.5 | 11.10 | 165.9 |

四个套件上，纯仿真闭环 SFT 把真机成功率从零样本 Base Qwen 的 30.0% 提到 Lento 的 82.5%（+52.5 个百分点）。Lento 在 Multi-Object 上以 10/10 持平 Astra，在视觉与语言偏移下仍可靠（桌布扰动与指令跟随各 8/10、光照扰动 7/10），与 Base Qwen 差距最大的是指令跟随 8/10 vs 1/10。虽然闭源 Astra 达 97.5%，Lento 有显著实时速度优势：剔除网络上传抖动后，Lento 稳态每动作平均 0.89 秒、中位 0.97 秒，相对 Astra 的 11.10 秒均值 / 7.71 秒中位实现 12.5× 均值与 7.9× 中位加速，也比 Base Qwen 的 2.53 秒快 2.8×。即便计入机械臂物理运动，Lento 平均 70.8 秒完成一集，Astra 为 165.9 秒，缩短 2.3×。Astra 没有拉开更大的整集时长差距，是因为它每步执行成功率更高、重试更少，用更少轮次完成任务，抵消了部分较慢的单动作时延。相反，Base Qwen 中等的 83.4 秒并不代表完成任务快——在其 70% 的失败试验中，它常重复无产出动作直到触达步数上限而终止，并未完成任务。

图 9 展示物理 Franka 上杂乱场景、视觉扰动与实时人为干扰下的代表性零样本 rollout：在杂乱场景中依次把多个目标物体取到中央盘子，在绿/紫/青/红动态光照切换下持续抓放，在格子与花纹两种桌布上干净泛化，并在人于 episode 中途同时挪动玉米与靶盘时在线适应。

Lento 的零样本迁移不止于桌面抓放，还延伸到开放式世界知识任务与仿真训练中未出现的双臂本体（图 10）。结合 RoboPainter 的连续 3D 笔触控制与 Base Qwen 保留的多模态推理，Lento 在白板上临摹《戴珍珠耳环的少女》，通过写出缺失答案来解手写线性方程（$4x-3=25$）与实体 $4\times4$ 数独，从 A–Z 字母块池中拼出 LENTO，并做手势条件交互（读取伸出的手指数，一根放红椒、两根放玉米，待手离开工作区后执行抓放）。同一份 checkpoint 无任何真机微调，直接迁移到双臂 ARX X5 做弹琴、articulated 抽屉收纳、颜色匹配的分瓶与柔性布料污渍擦拭，迁移到双臂 YAM 做机械键盘打字与颜色匹配的方块分拣。于是，一个原本无法控制硬件的基座模型，把通用视觉理解直接变成了落地的闭环物理行动。

---

## 📐 4 训练 Lento 1.0：纯仿真闭环轨迹 SFT

基于 §2 的三能力诊断，本节详述如何在 Min ARI $\mathcal{I}^{\star}$ 上整理能力对齐的闭环监督、纯在仿真中训练 Lento 的无 CoT Qwen3.8-27B 策略，并用受控消融验证每个设计选择。

### 4.1 Min ARI 上能力对齐的数据整理

我们不训练于理想化的离线示范，也不训练于式 (1) 中学习方差很高的无约束编程脚本，而是整理出约 6.6k 条经仿真验证、位于 $\mathcal{I}^{\star}$ 的闭环交互轨迹数据集 $\mathcal{D}$，覆盖四个已见基准来源，规范化自 GPT-6 Astra 与 Claude Opus 5.5 等闭源 VLM 的多轮仿真交互（附录 9 详述）。为对准 §2.2 诊断的三项核心能力，$\mathcal{D}$ 中的监督沿三个能力对齐的设计组织：

**语义查询路由（对准语义-空间定位）**：如 §2.2 所诊断，通用 VLM 能识别场景物体，却难以把当前操作阶段直接映射到精确像素坐标 $\langle u,v\rangle$。对 Lento，我们把 $\mathcal{I}^{\star}$ 中的 grounded target 参数化为经冻结开源 pointing model **MolmoPoint** 路由的自然语言语义查询，从而把「阶段级目标选择」与「像素回归」解耦（附录 10）。这一分解让 27B 策略专注于用自然语言决定机械臂下一步该移向哪个物体部位或放置区域，而把亚物体级的像素定位交给 MolmoPoint，消除图 5 中的干扰物与抓取区域错定位。

**规范化相对原语（对准 3D 相对运动）**：接触丰富的插入、articulated 拉拽、连续笔刷跟随这类行为没有点选捷径，必须从多视角 2D RGB 图像与机器人状态直接预测物理 3D 位移，而这一能力高度依赖大规模多模态空间预训练。为在几千条轨迹上做 SFT，我们把 $\mathcal{D}$ 中单臂、双臂、移动底盘-躯干与连续笔刷动作统一规范化为 $\mathcal{I}^{\star}$ 的相对原语（`move_delta`、`move_base`、`move_torso`），支持图 6 中的双臂协同堆叠与移动导航。剥离无约束编程中的坐标运算抑制了学习方差，使有限数据能直接把预训练 2D 视觉表征标定成以米为单位的 Cartesian 位移；表 2 中残留的差距反映与 GPT-6 Astra 这类大型闭源模型在基础级空间预训练上的差别。

**闭环恢复监督（对准闭环自纠错）**：如 §2.2 所示，零样本 VLM 常假定脚本动作成功或重复失败命令，因为标准示范只记录无错执行。即便把离线示范编译成 $\mathcal{I}^{\star}$ 原语，它们也构成没有失败转移的名义开环序列。相反，我们整理的轨迹监督 cell 如何检查结构化执行回执以验证步骤结果并触发即时恢复（例如只在确认运动完成后才进入抓取，或在执行停滞时回退）。与只在名义示范上训练或屏蔽失败轮次的管线不同，保留真实的失败→恢复转移教会 Lento 通过 SFT 检测执行偏差并跨轮自纠错，如图 7 在零样本 VLABench 与物理 Franka 上的展示。

### 4.2 直接的无 CoT 训练目标与配方

既有 RUA 在行动前输出冗长的 CoT 推演，抬高了输出方差与轮次间延迟。虽然显式 CoT 有助于开放式长程规划，但在 $\mathcal{I}^{\star}$ 下的语义-空间定位、3D 相对运动与反馈驱动恢复，可以被直接内化进前向传播以实现低延迟控制，同时保持策略与未来 RL、自适应推理兼容。因此 $\mathcal{D}$ 中每一轮只监督短的规范 Python cell，不带任何文字评述；训练与部署全程关闭显式 CoT 推理，做直接的无 CoT 推理。以式 (2) 的因果输入上下文 $h_t$、并记规范 Python cell 的 token 序列为 $a_t=(a_{t,1},\dots,a_{t,|a_t|})$，我们在 $\mathcal{D}$ 上通过最小化「按 cell 归一化的负对数似然」优化 $\pi_\theta$，且只对当前 Python cell 的 token 计算，屏蔽系统、观测与历史 token（式 3）：

$$\mathcal{L}_{\mathrm{SFT}}(\theta)=-\frac{1}{|\mathcal{D}|}\sum_{(h_t,a_t)\in\mathcal{D}}\frac{1}{|a_t|}\sum_{j=1}^{|a_t|}\log\pi_\theta\big(a_{t,j}\mid h_t,a_{t,<j}\big)$$

为保留预训练视觉表征与通用世界知识（图 8），我们冻结 vision encoder，只用 AdamW 与 linear-warmup cosine 调度更新挂在语言模型注意力投影上的 LoRA 模块。完整超参与优化细节见附录 11。

### 4.3 受控训练消融

表 4 给出三 seeds 的受控消融，覆盖语义查询定位、$\mathcal{I}^{\star}$ 附近的 ARI 复杂度、以及闭环监督。所有 SFT 行都在匹配的 LIBERO-only 轨迹上训练 Qwen backbone；GPT-6 Astra 的无约束编码参考行复现表 1，Single-Turn Open-Loop 遵循图 3a 协议、在 $\mathcal{I}^{\star}$ 原语上不做多轮交互。

| 模型 | 变体 | LIBERO | LIBERO-Pro | RoboLab | VLABench | 平均 |
|---|---|---|---|---|---|---|
| Lento | 直接像素 $\langle u,v\rangle$ | 37.69 | 37.50 | 26.67 | 16.00 | 29.46 |
| **Lento（本文）** | 语义查询 + MolmoPoint | 76.80 | 76.20 | 35.00 | 16.00 | **51.00** |
| GPT-6 Astra | 无约束编码 | 80.00 | 84.00 | 63.89 | 79.80 | 76.92 |
| GPT-6 Astra | Min ARI ($\mathcal{I}^{\star}$) | 77.00 | 81.25 | 61.00 | 80.00 | 74.81 |
| Qwen SFT | 无约束编码 | 31.54 | 23.75 | 20.00 | 22.50 | 24.45 |
| **Lento（本文）** | Min ARI ($\mathcal{I}^{\star}$) | 76.80 | 76.20 | 35.00 | 16.00 | **51.00** |
| GPT-6 Astra | 单轮开环 | 67.95 | 33.75 | 14.17 | 26.00 | 35.47 |
| GPT-6 Astra | 多轮闭环 | 80.00 | 84.00 | 63.89 | 79.80 | 76.92 |
| Lento | 离线编译 cell | 30.00 | 21.30 | 2.50 | 2.50 | 14.08 |
| **Lento（本文）** | 闭环轨迹 SFT | 76.80 | 76.20 | 35.00 | 16.00 | **51.00** |

表 4 隔离了三项训练选择如何驱动 Lento 的泛化，并实证检验式 (1) 预测的倒 U 型效应。为让定位、接口复杂度与轨迹监督的消融严格受控，表 4 中所有 Lento 与 Qwen SFT 变体都只在匹配的 LIBERO 数据上微调，而非表 1 所用的完整多环境语料。

**第 1 组**：直接从 VLM 预测原始 2D 像素坐标，把高层目标选择与低层空间回归混在一起。在同样的 $\mathcal{I}^{\star}$ 下比较直接像素监督与经 MolmoPoint 的语义查询：解耦语义意图与像素定位把四套件均分从 29.46% 抬到 51.00%，在分布内、扰动与未见场景上一致获益，确认语义目标抽象是有限 SFT 数据下稳健定位的关键。

**第 2 组**：接口表达力直接支配图 2 倒 U 右侧的有限数据可学习性。在零样本 Astra 与「匹配 LIBERO 轨迹训练的紧凑 Qwen SFT」上比较无约束编码与 Min ARI：Astra 在两种接口下表现相近（76.92% vs 74.81%），但无约束编码严重伤害紧凑模型 SFT（24.45%），因为互相竞争的代码实现抬高了学习方差；把完全相同的监督规范化进 $\mathcal{I}^{\star}$，四套件均分翻倍到 51.00%，验证最小完备接口为紧凑 VLM 解锁有限数据泛化。值得注意的是，所有 LIBERO-only SFT 变体在四相机 VLABench 上都不超过 22.50%，而用完整四源多本体语料训练的 Lento 在表 1 中达 65.50%，凸显多本体多样性对跨仿真器 3D 迁移的作用。

**第 3 组**：即使有强定位与 Min ARI，真实操作也常偏离名义轨迹，闭环自纠错不可或缺。推理时把 Astra 限制为 $\mathcal{I}^{\star}$ 上的单次开环输出，四套件均分从 76.92% 掉到 35.47%，说明多轮反馈连前沿模型也必需；训练时把官方仿真示范编译成名义开环 $\mathcal{I}^{\star}$ cell（Offline Compiled Cells，附录 9.1），Lento 均分只有 14.08%、几乎消灭零样本迁移；监督真实的失败→恢复转移则把均分抬到 51.00%，确认策略必须在 SFT 阶段练习恢复，才能在线处理执行错误。

---

## ⚙️ 5 服务 Lento 1.0：用 RUAInfer 做实时闭环执行

Lento 在 $\mathcal{I}^{\star}$ 上内化了三项能力且无需显式 CoT，离散操作每轮规范 Python cell 中位长度 54–97 token、整体约 80 token（附录 9）。把这些短输出变成实时物理控制仍需低延迟运行时，为此我们构建 **RUAInfer**（图 11）。

在真实硬件上，响应式闭环控制面临两项运行时要求：动作之间必须最小化「上一次运动结束到下一次运动开始」的间隔延迟；执行期间必须对意外物理扰动迅速反应。RUAInfer 通过两个协同层应对：其一，§5.1 的**云侧加速**通过运动中急停、前缀上下文管理与多模型协同加速，联合加快策略生成、运动中监控与视觉感知；其二，§5.2 的**云边重叠**通过预停稳重叠精简机器人-云通信，减少动作间等待。

### 5.1 云侧加速

如图 11(a)，闭环执行涉及三个云侧组件：**Policy**（Lento 的动作生成 VLM 策略）、**Observer**（复用同一 VLM 权重监控进行中的运动）、以及用于视觉感知的 **Tools**。RUAInfer 通过运动中监控、前缀上下文管理与多模型协同加速，联合加速三者。

**5.1.1 Observer 协同执行与运动中急停**：Policy 在动作之间规划时，物体滑落或目标偏移等物理扰动可能发生在轨迹中途。为不部署单独模型地监控执行，Observer 在机械臂运动期间并发运行，共享 Lento 常驻的 27B VLM 权重、从共享观测缓冲读取实时帧。主动检查在仿真中 172.4 ms、物理 Franka 上 416.8 ms 完成，把 98% 以上的监控算力藏在机器人运动背后（表 16、附录 13.1.2）。检测到扰动时，RUAInfer 触发即时 mid-motion stop，中止当前运动并返回 interrupted 回执，让 Policy 立刻重规划。

我们在 LIBERO-Dynamic 的连续物理漂移下评估该设计：物体以 0.03 m/s 移动，推理期间物理时间实时推进。表 5 报告全部 40 个任务的结果：即便不开 Observer，用 RUAInfer 加速的 Lento 也把累计 LLM 时间相对 GPT-6 Astra 与长 CoT 的 PEAR-27B 降低约一个数量级，因规划期间目标漂移更少，总体成功率从 36.7% 与 41.3% 抬到 44.2%；启用 Observer 再加 5.0 个百分点到 **49.2%**，其中 Goal 类任务从 50.0% 升到 63.3%，因为中途急停提前截断陈旧轨迹并把整集时间降到 194.9 秒。

| 系统 | Spatial | Object | Goal | Long | 总体 | LLM 时间 (s) | 整集时间 (s) |
|---|---|---|---|---|---|---|---|
| PEAR-27B（无 Observer） | 40.0 | 46.7 | 43.3 | 16.7 | 36.7 ± 9.5 | 249.8 | 468.8 |
| GPT-6 Astra（无 Observer） | 25.0 | 65.0 | 50.0 | 25.0 | 41.3 ± 8.8 | 199.3 | 1,336.2 |
| Lento + RUAInfer（无 Observer） | 26.7 | 66.7 | 50.0 | 33.3 | 44.2 ± 2.9 | 23.5 | 207.6 |
| **Lento + RUAInfer（含 Observer）** | 30.0 | 70.0 | 63.3 | 33.3 | **49.2 ± 5.8** | 22.6 | **194.9** |

我们还在物理 Franka 上以实时人为扰动、跨 10 个 episode 验证运动中监控（表 6）：每次试验机器人把红盘左侧的玉米放进盘中，操作员对 5 种 episode 内扰动各施加两次（接近时前后挪玉米、搬运时左移或后移盘子、把已放置的玉米移回盘左侧）。两种配置都靠闭环重规划救回 8/10，而启用 Observer 与中途急停把含机器人-云网络传输的 edge-to-action 中位时延从 2.03 s 降到 1.74 s，平均整集时间从 88.3 s 降到 78.9 s——通过提前中止陈旧轨迹、削减无效行程。

**5.1.2 前缀上下文管理**：在共享 VLM 权重上协同执行 Policy 与 Observer，要求不同的上下文结构。常规多轮智能体跨轮交错过往图像、状态、Python cell 与执行回执，使视觉 token 与 KV 缓存随 episode 长度线性增长；把这样的增长历史喂给运动中检查，既拖慢 Observer 又污染 Policy 的 KV cache。RUAInfer 因此解耦两者的上下文布局。

在闭环操作中，一旦有实时相机视图，历史图像与中间状态就变得冗余。Lento 只保留最新图像 $o_t^{\mathrm{img}}$ 与当前状态 $s_t$，把先前的规范 Python cell 与执行回执 $\{(a_k,r_k)\}_{k=1}^{t-1}$ 与由 FastSAM-x + SigLIP2 维护的紧凑语义地图配对（附录 13.1.3）。为在不破坏 KV 缓存复用的前提下丢弃旧帧，RUAInfer 把策略上下文 $h_t$ 拆成「只追加的缓存 KV 前缀」与「可替换的 live tail」（式 4）：

$$h_t=\Big[\underbrace{\ell\ \|\ (a_1,r_1)\ \|\ \cdots\ \|\ (a_{t-1},r_{t-1})}_{\text{缓存 KV}}\ \Big\|\ \underbrace{s_t\ \|\ o_t^{\mathrm{img}}}_{\text{live tail}}\Big]$$

每轮只把最新 cell 与执行回执追加到缓存 KV 前缀，并用 $(s_t,o_t^{\mathrm{img}})$ 替换 live tail，在有界上下文内维持最高 **70% 的 KV cache 命中率**（附录 13.1.3）。判断进行中的运动是否遇到扰动无需轨迹历史：Observer 完全丢弃 episode 历史，只对比运动前的参考旧帧与实时新帧，使每次检查成本恒定、且不触碰 Policy 的 KV cache。

**5.1.3 多模型协同加速**：解耦角色执行与上下文布局后，每个闭环轮次仍横跨 27B VLM 与 MolmoPoint、FastSAM-x + SigLIP2 等感知工具。把这些模型当作孤立端点服务，会反复跨进程序列化相机帧并造成 GPU 争用。RUAInfer 通过四种机制联合加速三个云侧组件（硬件细节见附录 13.1.4）：

- **共享观测**：相机帧一次进入共享观测缓冲，Policy、Observer、感知工具原地读取同一观测，无需重复解码或序列化。
- **池化、无争用共置**：Observer 共享 Policy 常驻 VLM 权重，轻量感知模块池化进统一的 vLLM 运行时，避免重复内存开销与多进程 GPU 争用。
- **保视觉精度的短动作解码**：保持 vision encoder 全精度以准确做 3D 定位，同时用低比特量化加速语言解码，并在 Python 代码块闭合时提前终止。
- **有界上下文上的结构化投机解码**：规范 Python cell 与固定坐标 schema 支持高接受率的 speculative decoding，前缀上下文管理则把 prefill 与 KV 带宽严格约束住。

图 12 在 8×A800、8×H100、1×B300 上比较中位 VLM 策略解码时间与仿真动作间隔（在 §5.2 云边重叠之前）：RUAInfer 在 8×H100 上达 0.93 s、在 1×B300 上达 **0.57 s** 的亚秒级动作间隔，凸显两点优势。其一，与云端托管的 GPT-6 Astra 不同，策略与感知共置把端到端时延从 10.25 s 降到 0.57 s（18.1×），相对原生 vLLM 的 5.81 s 快 10.3×。其二，即便 PEAR-27B 在同一 Qwen3.8-27B backbone 上做本地加速，其长 CoT 轨迹与未剪枝视觉历史仍在 3.26 s 处卡住解码与 KV 带宽；把短结构化输出与有界上下文配上多模型协同加速，在单张 B300 上把中位端到端时延再降 5.7×。

### 5.2 云边加速

§5.1 的亚秒级云侧加速消除了服务端算力瓶颈，但物理部署横跨机器人边缘工作站与远程云 GPU 集群。在物理 Franka 上，等机械臂完全停稳再上传相机帧并跑云端感知，会在连续动作之间加入 1,380 ms 的停顿。

为隐藏这一传输与感知延迟，RUAInfer 把紧凑二进制分帧与预停稳重叠、感知预热配对（图 11b、附录 13.2）：当进行中的运动进入末段减速阶段，机器人边缘就把早期相机预览流传到云端；预览到达后，RUAInfer 在后台预编码视觉特征并预热感知工具，同时机械臂完成停稳。一旦机械臂停下，边缘只发送紧凑的最终位姿，于是目标定位与策略规划能立刻在预热好的特征上运行，无需等待图像编码。如表 7，云边重叠把物理 Franka 上的「观测到策略」等待从 1,380 ms 降到 **97 ms**，实现 14.2× 加速。

| 传输模式 | 观测上传与感知 | 观测到策略等待 (ms) |
|---|---|---|
| 停稳后同步上传 | 臂停稳后（串行） | 1,380 |
| **预停稳重叠（本文）** | 臂减速期间（重叠） | **97** |

---

## 💡 6 局限与未来展望

我们提出了 Lento：一个通过在 Min ARI（$\mathcal{I}^{\star}$）上平衡近似偏差与学习方差构建的开源权重实时 RUA，无需显式 CoT 即内化语义-空间定位、3D 相对运动与闭环自纠错，并把前缀上下文管理与 RUAInfer 的多模型云服务、云边重叠协同设计。虽然 Lento 是首个同时满足实用物理部署的泛化与时延要求的 RUA，若干重要局限仍指向未来研究：

- **接口覆盖范围**：$\mathcal{I}^{\star}$ 面向单臂、双臂与移动平台上使用运动学位姿与位移原语的平行夹爪本体。涉及多指灵巧手、高速动态接球、柔性布料或线缆塑形、顺应力反馈装配的任务，在纯运动学原语下会重新引入近似偏差，这促使把我们的偏差-方差接口收缩方法扩展到混合阻抗或触觉条件接口。
- **残留能力差距与 RL**：如表 2 与消融所示，无 CoT 闭环轨迹 SFT 让语义-空间定位与闭环自纠错接近云端前沿智能体，而 3D 相对运动与精细接触对齐仍是主要残留差距。由于 $\mathcal{I}^{\star}$ 已约束动作空间并把闭环 rollout 加速一个数量级以上，把 Lento 初始化与 $\mathcal{I}^{\star}$ 内轻量的结果驱动在线 RL 结合是自然下一步。更广泛地，随模型规模、数据量 $N$ 或在线 RL 预算增长，式 (1) 的学习方差约束会放松，允许未来系统重访偏差-方差谱上更丰富的接口。
- **部署形态**：当前部署把 Lento 的 RUAInfer 推理角色放在云 GPU 上，通过云边重叠连到机器人工作站。虽然预停稳重叠能在有线或稳定无线链路上隐藏广域传输与感知开销，但在带宽受限的野外环境运行、或把 VLM 策略与高频反应式 VLA 控制器配对，都要求把推理搬到离机器人更近的位置。由于 RUAInfer 已在共享会话与遥测平面上把逻辑推理角色（含预留的反应式 VLA actor 槽位）解耦到云后端（vLLM、SGLang）与机器人端推理引擎（Strata9），把它扩展到 SLO 感知的跨角色优先级抢占（反应式 VLA actor > Observer > MolmoPoint > VLM policy），并把 $\mathcal{I}^{\star}$ 的能力压缩到机器人板载算力上，是自然的后续步骤。

---

## 🧠 7 相关工作 (Related Work)

Lento 建立在智能体化机器人控制、多模态智能体训练与低延迟 LLM 服务的近期进展之上。下文把它置于 RUA 框架、RUA 训练范式与多模型具身推理服务三类中定位。

**RUA 框架**：RUA 借 VLM 解读视觉场景、通过结构化工具与代码指挥机器人，补充了把观测直接映射到低层动作的端到端 VLA 路线。早期系统探索面向操作的代码生成与视觉提示，以 Code as Policies 与 PIVOT 为代表。近期框架为 GPT-6 Astra 这类前沿或通用 VLM 配备感知模块、运动原语、动作预演、原生 ROS 2 工作区与可复用技能库，包括 Harness VLA、PyRUA-Lean、ASPIRE、GaP、ENPIRE、WAA、MotorMind、OpenRUA。这些表达力强的工具箱、技能库与编码工作区适合前沿规模模型或在线 RL 场景；但以 §2 的偏差-方差分析来看，在「从固定数据训练紧凑、无 CoT 的开源权重模型以实现低延迟控制」这一目标设定下，把接口扩展到 $\mathcal{I}^{\star}$ 之外只带来可忽略的天花板增益，却抬高学习方差与运行时延迟。

**RUA 训练范式**：训练开源权重 RUA 与 harness engineering 一同兴起，汲取了为 computer-use agent（CUA）发展的 SFT 与 RL 管线。近期机器人工作研究文本动作格式上的监督学习、在前沿 harness rollout 上先轨迹 SFT 后 RL、以及直接从仿真或合成环境奖励做多轮 RL。这些工作反映接口与训练设计空间中各异的偏差-方差权衡，常把预设接口与显式 CoT 或多轮 RL 配对。与它们互补，Lento 直接在 Min ARI（$\mathcal{I}^{\star}$）上运行，以高样本效率、无显式 CoT 地内化全部三项核心操作能力，并把这一简洁策略与 RUAInfer 的云侧/云边加速配对，实现实时物理部署。

**低延迟服务**：vLLM、SGLang 等高吞吐 LLM 引擎配上前缀 KV 缓存与投机解码，大幅加速了独立的请求-响应生成。在机器人领域，PEAR 通过持久 decode megakernel 与 Four-Over-Six NVFP4 量化，在 Blackwell GPU 上加速单模型长 CoT 解码。然而物理闭环 RUA 面对的是超出单模型 token 解码的系统级瓶颈：云侧每轮要在多轮历史上协调 VLM 策略与辅助感知模型，并监控进行中的运动是否出现意外扰动；跨机器人-云链路，停稳后同步上传帧与图像编码进一步拖慢动作间切换。RUAInfer 联合处理这两层：云侧在共享观测缓冲与前缀上下文管理之上，协同加速 VLM 策略、用于运动中监控与急停的权重共享 Observer、以及池化感知工具；跨云边边界，则通过预停稳重叠把观测传输与感知预热藏在机械臂末段减速里。

---

## 📎 附录要点（Appendix Highlights）

- **附录 8 · Model and System Card**：模型、接口、训练与运行时的完整规格索引；论文正文多次引用此节作为发布清单。
- **附录 9 · Curated Closed-Loop Dataset / Offline Compiled Cells Baseline**：6,584 条轨迹来自四个仿真源，规范化自闭源 VLM（GPT-6 Astra、Claude Opus 5.5）的多轮仿真交互；规范 Python cell 中位长度 54–97 token、整体约 80 token。附录 9.1 说明把官方示范编译成名义开环 cell 的 5,139 条 baseline 构造方式，对应表 4 中 14.08% 的失败对照。
- **附录 10 · Min ARI 规格、上下文格式与 Prompt**：10.1 给出五个原语签名与两阶段 cell 执行；10.2 说明经 MolmoPoint 与标定 RGB-D 深度反投影实现的语义-空间定位；10.3 给出结构化执行回执、紧凑语义地图与前缀上下文管理；10.4 给出系统与环境 prompt 规格。
- **附录 11 · 训练超参、优化配方与分布式基础设施**：冻结 vision encoder、LoRA 挂在语言模型注意力投影，AdamW + linear-warmup cosine。
- **附录 12 · 评测基准、诊断指标与逐套件协议**：12.1 为仿真基准规格与协议；12.2 为能力级诊断指标与通用 VLM 评测定义；并给出表 13（各开源 RUA 分项）、表 14（纯相对运动）、表 15（救回成功率）的逐基准拆解。
- **附录 13 · RUAInfer 云侧与云边加速细节**：13.1.1 控制/数据平面与声明式栈编排；13.1.2 Observer 协同执行与运动中急停（含表 16 的检查耗时与 98%+ 隐藏比例）；13.1.3 前缀上下文管理（70% KV 命中率、FastSAM-x + SigLIP2 紧凑语义地图）；13.1.4 多模型协同加速硬件细节；13.2 云边加速。
- **附录 14 · 物理硬件与真实世界评测**：14.1 给出 Franka、ARX X5、YAM 三平台与安全控制器；14.2 给出真实世界评测协议与失败审计，对应表 3 的四套件与图 10 的 11 项开放任务。

---

> ⚠️ **翻译仅供学习参考，如有歧义以原文为准。**
