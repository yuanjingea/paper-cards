# 论文翻译：RoLT: Robot Learning with Text

> 📄 对应论文原文：[RoLT: Robot Learning with Text](https://arxiv.org/abs/2612.30082)
> 翻译者：@CGmoke
> 最后更新：2026-12-29

---

## 📝 翻译说明

- 翻译范围：**全文翻译**（摘要 + §1–§5 正文），不含图片、参考文献列表（按仓库惯例）；表 1–6 的关键数据与图 1–11 的图注要点汇总于文末「附录要点」。
- 翻译原则：直译为主，专业术语保留英文（VLM / VLA / RDP / chunk / prompt / backbone / token 等）。
- **为满足「英文论文保留原文」的要求，文首先给出完整英文 Abstract 原文，再接中文全译。**
- 论文中的行内引用保留 `(Author, Year)` 形式，便于对照原文定位，不逐条翻译。

| 英文 | 中文 | 备注 |
|------|------|------|
| Vision Language Model (VLM) | 视觉语言模型 | 保留缩写 VLM |
| Vision Language Action Model (VLA) | 视觉语言动作模型 | 保留缩写 VLA |
| Ramer–Douglas–Peucker (RDP) | RDP 算法 / 稀疏关键点表示 | 1972/1973 年出自曲线多边形逼近与制图学 |
| error bound $\tau$ | 误差界 $\tau$ | 单位随动作空间而定（mm 或 °） |
| dense action / sparse action | 稠密动作 / 稀疏动作 | |
| action chunk | 动作块（chunk） | 一次规划输出的一组连续动作步 |
| key point / keyframe | 关键点 / 关键帧 | |
| linear interpolation | 线性插值 | |
| plan-after-execute | 先执行后规划 | PWE 之外的默认版本 |
| plan-while-execute (PWE) | 边执行边规划 | 本文提出的重叠策略 |
| robot idle time | 机器人空闲时间 | 规划期间机器人等待的时长 |
| special action token | 特殊动作 token | RT 系列 / FAST tokenizer 路线 |
| action head / action expert | 动作头 / 动作专家 | OFT、diffusion、flow-matching 等 |
| cross entropy | 交叉熵 | |
| output prefix | 输出前缀 | PWE 中放入已规划动作的位置 |
| streaming | 流式执行 | 不等整个 chunk 生成完即开始执行 |
| action ensembling (AE) | 动作集成 | VLA-0 + AE 中的对照项 |
| backbone | 基座模型 | |
| system-one / system-two | System 1 / System 2 | 快速反应式 / 慢速推理式 |

---

## 📖 原文摘要（Original Abstract，保留原文）

> Language models achieve impressive general intelligence leveraging universal text supervisions and large scale training. However, direct robot learning with text is still considered sub-optimal. State-of-the-art (SOTA) relies on vision language action models (VLAs) with extra architectures/losses not compatible with standard vision language model (VLM) training. This work rethinks the necessity of VLAs and proposes RoLT, a surprisingly simple and strong method for robot learning with text. We reveal two bottlenecks for text-based approaches: 1) Model task-irrelevant details with text hurts performance. 2) Consume single time-step inputs is sub-optimal. RoLT solves them by: 1) Predicting sparse Ramer–Douglas–Peucker actions. 2) Using 2 time-step visual inputs. With standard VLM training, RoLT achieves 99.1%, 88.9% and 61.0% success rates on LIBERO, RoboTwin 2.0 and RoboCasa-GR1, outperforming SOTA VLAs with similar or more training budgets. Leveraging standard LLM acceleration techniques and a simple plan-while-execute strategy, RoLT fully removes robot idle time, achieving max control rates (15-20Hz) on all three benchmarks.

---

## 📖 摘要（中文全译）

语言模型借助通用的文本监督与大规模训练，已经展现出令人印象深刻的通用智能。然而，直接用文本做机器人学习仍被认为是次优选择。当前最佳（SOTA）方案依赖视觉语言动作模型（VLA），它们带有与标准视觉语言模型（VLM）训练不兼容的额外架构与损失函数。本文重新审视 VLA 的必要性，提出 **RoLT**——一个出人意料地简单却很强的、用文本做机器人学习的方法。我们揭示了基于文本的方法的两个瓶颈：1）用文本去建模与任务无关的细节会损害性能；2）只消费单时间步输入是次优的。RoLT 通过两点解决它们：1）预测稀疏的 Ramer–Douglas–Peucker（RDP）动作；2）使用 2 时间步视觉输入。采用标准 VLM 训练，RoLT 在 LIBERO、RoboTwin 2.0 和 RoboCasa-GR1 上分别取得 99.1%、88.9% 和 61.0% 的成功率，超过训练预算相当或更多的 SOTA VLA。借助标准的 LLM 加速技术与一个简单的边执行边规划（plan-while-execute）策略，RoLT 完全消除了机器人空闲时间，在三个基准上都达到最大控制速率（15–20 Hz）。

---

## 🔑 1 引言 (Introduction)

视觉语言模型（VLM）以文本作为统一接口来学习各类任务。这种统一同时简化了训练与推理，并使有效的数据规模化成为可能，从而获得出色的零样本泛化能力。然而，用文本做机器人学习仍被认为是次优的。视觉语言动作模型（VLA）中那些面向动作的复杂设计——特殊动作 token（Pertsch et al., 2025）、解码器（Kim et al., 2025a）、动作专家（Intelligence et al., 2025）——被认为更能达到 SOTA。这不仅需要额外的设计工作，也让机器人学习成为与标准 VLM 混合数据训练相分离的独立阶段，效率和可扩展性都差得多。

尽管近期的闭源模型（OpenAI, 2026）在机器人领域展现出令人印象深刻的 System-2 能力，但复杂的推理 / tool calling 链条使其速度大受限制。而由于模型规模巨大、数据与训练配方未知，它们的行为无法在开源模型中复现。因此，在成本约束下做实时控制，VLA 风格的 System-1 模型仍然是必需的。本文聚焦于训练 System-1 机器人策略的简单且可扩展的方式，与 agentic 方法**正交**。

已有工作偏好 VLA 而非「文本 + VLM」，主要基于两条被主张的理由（Kim et al., 2025a）：1）离散（文本）token 难以建模细粒度的动作细节，因而采用连续动作表示的 VLA 更准确；2）VLM 的自回归本质限制了速度，难以实现实时控制。

然而，近期工作已显示出一个清晰趋势：标准 VLM 能够理解细粒度的 2D（Jiang et al., 2026）与 3D（Cai et al., 2025；Cai et al., 2026），并超过带有复杂任务专用设计的专家模型（Liu et al., 2024；Yin et al., 2023）。与此同时，LLM 推理技术（Kwon, 2025；Gloeckle et al., 2024）的进步，提供了简单而标准的方法把 VLM 加速若干个数量级。

受这些观察启发，我们重新审视用文本做机器人学习，并揭示三个有趣的发现：1）用特殊 token 表示动作，不如使用那些从大规模预训练中已获得相应语义的普通文本 token；2）用文本表示 + 交叉熵去建模与任务无关的动作细节会损害性能；3）只消费单时间步视觉输入是次优的。

我们提出 **RoLT**，一个出人意料地简单的方法来解决这些问题。RoLT 使标准 VLM 能够超过 SOTA VLA 的准确率，并以**零机器人空闲时间**达到实时速度。RoLT 直接以**纯文本**输出机器人动作。它不预测每个 chunk 的稠密动作，而是学习用 Ramer–Douglas–Peucker（RDP）表示（Douglas and Peucker, 1973）来预测稀疏动作。直观地说，RDP 用稀疏的点以及点之间的线性插值来逼近一条轨迹，并用一个有保证的误差界来决定稀疏程度。RDP 有效去除了稠密动作标签中与任务无关的细节，并把输出序列长度缩短 5 倍以上，这同时显著改善了准确率与速度。此外，不使用单时间步输入，而是采用 2 时间步视觉输入来进一步提升准确率。

与先前 / 并发的基于 VLM 的方法相比，RoLT 不依赖复杂的数据 / 标签增强（Goyal et al., 2025；Yi et al., 2026）、动作集成（Goyal et al., 2025）、特殊动作 token（Kim et al., 2024）、复杂 harness（Chen et al., 2026b），也不依赖带复杂 agentic 框架的大型闭源模型（OpenAI, 2026）。

采用标准 VLM 与文本监督，RoLT 在 LIBERO、RoboTwin 2.0 和 RoboCasa-GR1 上分别取得 99.1%、88.9% 和 61.0% 的成功率，超过训练预算相当或更多的 SOTA VLA（Community, 2026）。借助简单的边执行边规划策略与标准推理加速技术（Kwon, 2025；Gloeckle et al., 2024），RoLT 在全部 3 个数据集上还达到了实时的最大控制速率（15–20 Hz）。

尽管这只是一次初步探索，我们相信 RoLT 给出了一个清晰的信号：1）机器人学习比我们想的要简单得多；2）机器人动作并不是一种超出文本表示能力之外的特殊模态；3）机器人学习不需要成为与标准 VLM 训练相分离的过程。我们希望 RoLT 能促使社区重新思考：对机器人学习而言，什么才是（以及什么不是）必要的。

---

## 🧠 2 相关工作 (Related Work)

**用动作专家做机器人学习。** SOTA VLA 常采用连续动作表示与额外的动作头 / 动作专家。OpenVLA-OFT（Kim et al., 2025b）使用 MLP 式动作头与 query tokens 做并行动作解码，并用 L1 回归损失训练模型。近期工作也探索了 diffusion 与 flow-matching 头（Black et al., 2024；Liu et al., 2025b；Intelligence et al., 2025）。StarVLA（Community, 2026）在相同设置下系统比较了不同的头设计，指出 diffusion 头并不优于简单的 OFT 头。到目前为止，基于动作头的 VLA 仍然优于 VLM 方法（Kim et al., 2024；Goyal et al., 2025），取得更高的准确率与实时速度。

**用特殊动作 token 做机器人学习。** 早期 VLA 也探索过特殊动作 token。RT 系列（Brohan et al., 2022；Brohan et al., 2023）开创了这一设计：在 VLM 词表中预留 256 个 token 来表示离散动作空间。OpenVLA（Kim et al., 2024）进一步提出两阶段预训练 + 微调策略，用包含不同场景与机器人的开源大规模数据集（O'Neill et al., 2024）做预训练，微调阶段聚焦下游机器人与任务。FAST tokenizer（Pertsch et al., 2025）利用离散余弦变换生成高度压缩的动作 token 空间，使训练更快更准。近期工作（Community, 2026；Kim et al., 2025b）表明，使用离散动作 token 往往不如采用动作专家与连续动作表示的 VLA。

**用文本做机器人学习。** 近期工作也探索了用纯文本 + 标准 VLM 做机器人学习。VLA-0（Goyal et al., 2025）对输入施加 image tiling、action string masking、image jitter，并且需要用集成的动作预测、在每一个动作步上重新规划，才能最大化准确率。并发工作（Yi et al., 2026）还提出在腕部相机上渲染动作坐标，并在推理时使用 RGB-D 输入。尽管它们展现出有前景的学习能力，在相同训练数据下其准确率仍落后于采用连续动作表示的 VLA（Community, 2026）。在本文中，我们重新回到基于文本的机器人学习的基础问题，发现这些复杂的数据 / 标签增强并非达到 SOTA 所必需。我们表明：用稀疏动作表示过滤与任务无关的细节，以及加入多步输入，才是通往 SOTA 准确率与实时速度的两把钥匙。

**Agentic 机器人策略。** Agentic 机器人策略近期取得了令人印象深刻的 System-2 风格能力。它们不直接输出机器人动作，而是依靠 agentic 推理、写代码与 tool calling 来操纵机器人。这类方法的关键优势是泛化：无需在机器人动作数据上微调，若干工作（Chen et al., 2026a；Yang et al., 2026a）已展示超大规模闭源前沿模型以零样本方式操作机器人的能力。然而，如何训练一个模型来获得这种能力仍然未知，且这些方法因速度极为有限而实用性不足。

---

## 📐 3 方法 (Method)

如图 4 所示，RoLT 用文本输出与标准 VLM 做机器人学习。它以标准 SFT 训练，即文本监督 + 交叉熵——与 VLM 混合数据训练完全兼容。给定输入图像与 prompt，RoLT 直接把文本作为机器人动作输出。RoLT 的关键创新是预测稀疏的 Ramer–Douglas–Peucker（RDP）（Ramer, 1972）动作，这既去除了与任务无关的动作细节，又显著缩短了输出长度。结合 2 时间步视觉输入，RoLT 在训练预算相当或更多的条件下超过 SOTA VLA。借助标准 LLM 推理加速技术与一个简单的边执行边规划策略，RoLT 完全消除了动作规划期间的机器人空闲时间，在多个数据集与本体上达到最大控制速率（15–20 Hz）。

### 3.1 Ramer–Douglas–Peucker 动作

机器人动作在每个时间步可以写成一个 N 维向量 $\mathcal{A}_{t}$。其中大多数维度是连续值（例如旋转 / 平移），也有些是二值的（例如夹爪开 / 合）。

RoLT 不使用特殊 token（Kim et al., 2024）或固定数量的 bins（Goyal et al., 2025），而是输出带有相应语义的命令文本，例如以度为单位的旋转、以 mm 为单位的平移、单词 `open/close`。有意思的是，这种简单格式让**整数输出就足以用于连续控制**。为尽量缩短输出长度，若某条命令在连续步之间保持不变（例如机器人某部位静止），我们用 `=` 替代完整命令。如 §4 将展示的，这种简单做法适用于多种机器人与命令类型，例如末端执行器位姿与关节角。

已有的基于 VLM 的方法（Goyal et al., 2025；Kim et al., 2024）在准确率与效率上都有局限。我们认为这两类局限主要源于**预测稠密动作**：
- 就准确率而言，如图 9 所示，机器人训练数据包含与任务成功无关的动作细节，例如微小的动作抖动、关键动作之间中间点的精确位置。如 §4.2 将展示的，用文本与交叉熵建模这类与任务无关的细节会对模型准确率产生强烈的负面影响，因为轨迹的微小变化会显著改变预测中某些数字位（digits）的概率。我们推测，这也是此前方法（Goyal et al., 2025）能够借助动作集成来提升准确率的原因。
- 就效率而言，把稠密动作当作文本预测会让输出序列极长，限制自回归 VLM 的速度。

RoLT 通过把动作轨迹表示为**稀疏关键点 + 线性插值**来解决这些问题。具体地，给定一个含 K 个稠密动作步的 chunk，我们应用 RDP 方法（Ramer, 1972）把 K 约简到 K' ≪ K，其中每个动作 chunk 的 K' 取值由预设的误差界 $\tau$ 决定（单位取决于动作空间）。直观上，$\tau$ 保证由这 K' 个关键点线性插值生成的轨迹，与原始 K 个稠密点的距离保持在 $\tau$ 以内。

如图 4 右下所示，RDP 首先把每个 chunk 的第 K 个点加入关键点，然后从起点开始遍历其余 K−1 个点。只有当某点到「前一个关键点（或起点）与第 K 个点所连直线」的距离大于 $\tau$ 时，才把它保留为关键点。对于夹爪开 / 合这类二值状态变化的动作，我们直接把它加入关键点以保证操作精度。

图 4 给出了 LIBERO 上的一个动作格式样例。对 K' 个关键点中的每一个，都有一个可选的二值状态变化（如夹爪 open/close）以及若干数字，其中 $\Delta t$ 是距前一个关键点的（稠密）步数，其余数字是相应的动作，例如旋转或平移。如 §4.2 将展示的，稀疏 RDP 动作表示能显著提升准确率，同时把输出长度缩短 5 倍以上。

**2 时间步视觉输入。** 与此前的 VLA / VLM 相比，RoLT 不需要特殊动作 token / 动作头（Community, 2026）、复杂的数据 / 标签增强（Goyal et al., 2025；Yi et al., 2026），也不需要 RGB-D 输入（Yi et al., 2026）。如 §4.2 所示，加入复杂的数据 / 标签增强在经验上并不能提升模型准确率。我们确实发现有用的一个简单做法是加入来自历史时间步的额外帧；为简单起见，RoLT 使用 2 时间步视觉输入，把更复杂的方案留作有趣的后续工作。

### 3.2 消除机器人空闲时间

RoLT 仅用标准 LLM 推理加速技术就能达到实时速度。实践中我们采用无损加速：vLLM（Kwon, 2025）、streaming（不等整个 chunk 全部生成完就执行动作）以及 DFlash（Gloeckle et al., 2024）。这些技术已把每 chunk 的机器人空闲时间降到 100 ms 以下，实际达到 15 Hz 的控制速率。

剩余的等待时间主要是输入编码与首个动作的解码时间，它们可以被我们的**边执行边规划（plan-while-execute）**策略完全消除。如图 5 所示：不是在 T−8 到 T−1 步全部执行完之后才规划 T 到 T+7 步，而是在上一个动作 chunk 的 T−2、T−1 两步仍在执行时，就规划 T 到 T+5 步。在边执行边规划期间，我们喂入 T−2 时刻的图像，并把已规划好的 T−2、T−1 步动作加入输出前缀，用来规划 T 到 T+5 步。这样一来，规划被强制与 T−2、T−1 时刻正在进行的动作相兼容。有意思的是，边执行边规划不仅完全消除了机器人空闲时间、在各基准与各本体上达到最大控制速度，而且在用相应格式数据做少量微调后，有时还能提升模型准确率。

---

## 📊 4 实验 (Experiments)

**实现细节。** 除非另有说明，我们使用 Qwen3.5-4B（Yang et al., 2025）作为主要 VLM 基座。遵循（Community, 2026），我们在 LIBERO（Liu et al., 2023）、RoboTwin 2.0（Chen et al., 2025）与 RoboCasa-GR1（Nasiriany et al., 2024）上分别训练与评测 RoLT，**不使用共训（co-training）或机器人预训练**。对 LIBERO，我们预测末端执行器位姿变化；对 RoboTwin 与 RoboCasa-GR1，我们预测关节角变化。这使我们能够验证 RoLT 在多种机器人类型与控制命令上的实用性。我们同时报告图 5 中提到的「先执行后规划」（plan-after-execute）与「边执行边规划」（plan-while-execute）两个版本的结果。为最大化 plan-while-execute 的性能，我们从 plan-after-execute 版本初始化模型，并用对应格式的数据以原训练预算 0.3× 的量做微调。

各基准的评测遵循现有 VLA 的标准（Community, 2026）。我们的训练超参也大多沿用标准 VLM SFT：Muon 优化器（Liu et al., 2025a）、cosine 学习率调度（0.1 warmup ratio）、Bfloat16、Flash Attention 2、FSDP2。训练主要在 4–8 张 GB300 GPU 上完成。表 1、表 2 分别给出训练 plan-after-execute 与 plan-while-execute 模型时各数据集特有的超参数。

与 LIBERO 格式类似，RoboTwin 2.0 与 RoboCasa-GR1 中的动作 prompt 格式，对每个 RDP 关键动作遵循 `△t | | 左臂命令 | | 右臂命令 ;` 的模式。例如若输出为 `17 | | = | | 0 -1 -4 9 2 -2 close`，表示 17 步之后左臂保持不变，而右臂关节 1–6 相对当前变化 (0, -1, -4, 9, 2, -2) 度，且右夹爪在 17 步后闭合。

### 4.1 主要结果 (Main Result)

如表 3 所示，RoLT 大幅超过已有的 VLM 基线（Yi et al., 2026；Goyal et al., 2025）。在相同的逐 chunk 解码条件下，把 LIBERO 上最好的 VLM 结果从 94.7% 提升到 99.1%，超过了使用相同基座、相同训练数据与 2 时间步视觉输入的 SOTA VLA（OFT + our setting）。在 RoLT 之前，即便采用需要每步重新规划的集成预测，VLA-0 仍不及主流 VLA；若不做集成预测，这一差距更大（92% 对 SOTA VLA 的 97+%）。我们还训练了一个 0.8B 模型，使用与并发工作 EASG 相同的基座，取得了显著更高的成功率（98.1% 对 83.3%）。

表 4 给出 RoboTwin 2.0 与 RoboCasa-GR1 的进一步结果，趋势类似：RoLT（plan-while-execute）在 RoboTwin 2.0 clean、RoboTwin 2.0 random、RoboCasa-GR1 上分别达到 89.3%、88.4% 和 61.0%，有时大幅超过 OFT + our setting（RoboCasa-GR1 上 51.2% 对 61.0%）。有意思的是，RoLT 甚至超过了某些带大规模机器人预 / 共训模型的准确率，例如 Qwen-VLA 与 π0.5。

图 6 比较了 RoLT 与基于 OFT 的 VLA 的成功率与速度。为公平比较速度，我们也为 OFT 模型开启 vLLM。我们展示图 5 中提到的两个 RoLT 版本。可以清楚看到：plan-while-execute 版本在所有数据集上都位于 Pareto 前沿；plan-after-execute 版本也比 OFT 准确率更高，并具有约 15 Hz 的合理控制速率。

综合准确率与速度结果，我们首次表明：即便是 System-1 机器人控制，也可以由简单的「文本 + VLM」解决。此前方法中被广泛采用的许多复杂设计——VLA 中的特殊动作 token / 动作头 / 动作专家，以及其他基于 VLM 方法中的复杂数据 / 标签增强——都不是达到 SOTA 的必要条件。

### 4.2 分析 (Analysis)

我们对 RoLT 做了详细分析以理解其行为。为简单起见，实验中使用 plan-after-execute 版本，RoboTwin 2.0 的结果取 clean 与 random 的平均。

为理解每个设计选择如何影响 RoLT，图 7 展示了逐步加入 / 移除不同组件时的准确率与输出 token 长度。没有 RDP 动作表示与 2 时间步输入时，基于文本的机器人学习只达到 94.0% 的成功率，远落后于基于 OFT 的 VLA。加入 2 时间步输入后，成功率提升到 95.6%。对照表 3 中的 OFT + our backbone 与 OFT + our setting 可以看出，VLA 从额外历史帧中的获益更少。而使用我们的完整方法（即加入 RDP 动作表示）后，成功率超过基于 OFT 的 VLA 并达到 99.1%。同时，加入 RDP 使输出序列长度缩短约 5 倍。

有意思的是，如图 7 所示，使用特殊动作 token（每个动作 bin 一个 token）也能显著缩短输出序列长度，因为 Qwen3.5 用 1 个 token 表示整数中的每一位数字。然而与 RDP 不同，它把成功率从 95.6% 降到 92.8%。这不仅证明了在输出中使用带相应语义的普通文本 token 的优势，也表明**基于文本的机器人学习的瓶颈并不在于输出序列长度**。

图 8 分析了不同 RDP 阈值 $\tau$ 下 RoLT 的成功率。我们观察到在全部 3 个基准上一致的行为：在某个最优值之前，增大 $\tau$ 会稳步提升模型准确率。结合上文提到的特殊动作 token 结果可以清楚看出：RDP 的收益并非来自缩短输出长度，而更多来自滤除与任务无关的细节、简化模型训练。

图 9 进一步用 RDP 轨迹样例说明训练期间它有效滤掉了哪类与任务无关的细节。对包含平滑轨迹的数据集（如 RoboTwin 2.0），RDP 可以避免建模每个稠密动作点的精确位置，把注意力集中在真正导致任务完成的关键动作上。例如够到物体的关键是实际方向、距离以及到达该点的时间；起点与终点之间采样轨迹点长什么样并不重要。某些数据集（如 RoboCasa-GR1）还会包含含噪轨迹，稠密动作标签里存在微小抖动；此时 RDP 也能去除噪声训练信号，这对文本监督是有利的。

不同于 RoLT，已有的基于文本的机器人学习方法（Goyal et al., 2025；Yi et al., 2026）依赖复杂的数据 / 标签增强。如表 5 所示，无论是否加入 1）color jitter、2）action label masking、3）tiled images（正是 Goyal et al., 2025 的关键），RoLT 的成功率都相差无几。

图 10 分析了不同 2 时间步视觉输入间隔下 RoLT 的成功率。有意思的是，与 RDP 阈值不同，成功率并不总是随 2 时间步间隔先升后降。在 RoboTwin 2.0 上，成功率实际上先下降、再上升，直到 2 s 之后趋于稳定。

如表 4 所示，我们的 plan-while-execute 模型把 plan-after-execute 模型的成功率从 58.5% 提升到 61.0%。为判断这一提升是来自更长的训练还是规划模式的改变，我们还用与 plan-while-execute 相同的设置微调同一 checkpoint，只是数据换成 plan-after-execute 的。如表 6 所示，所得模型准确率为 57.0%，甚至比不微调更差。因此，plan-while-execute 带来的额外准确率提升来自**训练数据与预测模式的改变**，而非额外的模型训练。

如表 4 所述，我们也比较了不初始化自 plan-after-execute 模型、直接从零训练 plan-while-execute 模型的情况，成功率相近。

表 1 提到，我们在 LIBERO、RoboTwin 2.0、RoboCasa-GR1 上分别训练 7、1、1 个 epoch。这些训练预算足以让模型收敛而不过拟合数据。相比之下，SOTA VLA 往往需要长得多的训练，例如 StarVLA 大约需要 23、4.4、4.3 个 epoch 才能完全收敛。我们推测这是因为 VLA 需要从零训练动作头 / 动作专家，比直接微调「所有组件都已被预训练过」的 VLM 更费力。

**速度分析。** 图 11 展示了不同速度优化对 RoLT 的影响。vLLM + streaming 已达到 14.5 Hz 的控制速度，每 chunk 机器人空闲时间为 151 ms；加入 DFlash 后该时间进一步降到 98 ms；再加入 plan-while-execute 策略，成功去掉全部剩余空闲时间，达到 20 Hz 的最大控制速率。

---

## 💡 5 结论 (Conclusion)

我们提出 RoLT，一个用文本输出与标准 VLM 做机器人学习的简单方法。RoLT 的主要贡献是：1）用稀疏的 RDP 动作表示在显著缩短输出长度的同时简化训练；2）用 2 时间步视觉输入提升基于文本的机器人学习的准确率；3）用边执行边规划（plan-while-execute）策略完全消除机器人规划空闲时间，同时提升成功率。在标准 VLA 的单数据集训练与评测协议下，RoLT 一致且显著地超过训练预算相当或更多的 SOTA VLA。与已有的基于 VLM 的方法相比，RoLT 不需要闭源模型、复杂的数据 / 标签增强，也不需要 agentic 框架。我们希望这项研究能促使社区重新思考：对机器人学习而言，什么才是（不）必要的。

---

## 📎 附录要点（表 1–6 关键数据 + 图 1–11 图注要点）

> 按仓库惯例，翻译不含图片与参考文献列表；此处汇总正文表格数据与图注要点，便于对照速览卡。

### 表 1：训练 plan-after-execute 模型的超参数

| 超参数 | LIBERO | RoboTwin 2.0 | RoboCasa-GR1 |
|--------|--------|--------------|--------------|
| 学习率 | 2.5e-4 | 1e-4 | 2.5e-5 |
| Batch size | 384 | 64 | 256 |
| 训练步数（epoch） | 5000 (7) | 95000 (1) | 23516 (1) |
| RDP 阈值 $\tau$ | 25mm / 12.5° | 1° | 8° |
| 2 步输入间隔 | 0.2s | 2.0s | 0.2s |

### 表 2：训练 plan-while-execute 模型的超参数（未列出的与表 2 同）

| 超参数 | LIBERO | RoboTwin 2.0 | RoboCasa-GR1 |
|--------|--------|--------------|--------------|
| 学习率 | 1.25e-4 | 2e-5 | 2.5e-5 |
| 训练步数 | 3000 | 28500 | 7055 |

### 表 3：LIBERO 结果（成功率 %）

OFT + our backbone 指把 StarVLA 配方应用到与 RoLT 相同的基座；OFT + our setting 同时使用相同基座与 2 时间步视觉输入。Ours (0.8B) 使用 Qwen3.5-0.8B，与 EASG 相同以便公平比较。VLA-0 与 VLA-0 + AE 分别指不带 / 带动作集成。

| 模型 | 预训练 | Spatial | Object | Goal | Long | Avg |
|------|--------|---------|--------|------|------|-----|
| **VLAs** | | | | | | |
| π0.5 | Yes | 98.8 | 98.2 | 98.0 | 92.4 | 96.9 |
| OpenVLA-OFT | Yes | 97.6 | 98.4 | 97.9 | 94.5 | 97.1 |
| MolmoAct2 | Yes | 97.8 | 100.0 | 97.8 | 93.2 | 97.2 |
| Qwen-VLA | Yes | - | - | - | - | 97.9 |
| UCAG-P | Yes | 98.8 | 98.6 | 99.2 | 96.4 | 98.3 |
| StarVLA-π | No | 98.8 | 99.6 | 95.8 | 88.4 | 95.7 |
| StarVLA-OFT | No | 97.8 | 98.6 | 96.2 | 93.8 | 96.6 |
| OFT + our backbone | No | 98.8 | 99.8 | 97.8 | 94.6 | 97.8 |
| OFT + our setting | No | 99.0 | 100.0 | 98.4 | 95.8 | 98.3 |
| **VLMs** | | | | | | |
| EASG | No | 92.5 | 93.8 | 83.1 | 63.7 | 83.3 |
| VLA-0 | No | 94.0 | 97.0 | 92.8 | 84.0 | 92.0 |
| VLA-0 + AE | No | 97.0 | 97.8 | 96.2 | 87.6 | 94.7 |
| Ours (0.8B) | No | 98.8 | 99.6 | 98.6 | 95.4 | 98.1 |
| **Ours** | No | 99.6 | 100.0 | 98.2 | 98.6 | **99.1** |
| **Ours (Plan-while-execute)** | No | 99.0 | 99.8 | 99.4 | 98.0 | **99.1** |

图注要点：无需复杂增强、也不改动 VLM 架构，RoLT 大幅优于此前的 VLM 方法，并**首次**超过训练预算相当或更多的 VLA。

### 表 4：RoboTwin 2.0 与 RoboCasa-GR1 结果

| 模型 | 预训练 | RoboTwin 2.0 clean | RoboTwin 2.0 random | RoboCasa-GR1 |
|------|--------|--------------------|---------------------|--------------|
| **VLAs** | | | | |
| π0.5 | Yes | 82.7 | 76.8 | 37.0 |
| Qwen-VLA | Yes | 86.1 | 87.2 | 56.7 |
| VLAct-OFT | Yes | 92.5 | 90.8 | 54.0 |
| UCAG-P | Yes | 88.7 | 89.2 | 62.0 |
| StarVLA-π | No | 88.1 | 88.8 | 43.9 |
| StarVLA-OFT | No | 88.2 | 88.3 | 48.8 |
| OFT + our setting | No | 88.3 | 88.1 | 51.2 |
| **VLMs** | | | | |
| Ours | No | 88.2 | 88.0 | 58.5 |
| **Ours (Plan-while-execute)** | No | **89.3** | **88.4** | **61.0** |

图注要点：RoLT 在 RoboTwin 2.0 与 RoboCasa-GR1 上也超过 SOTA VLA，有时优势很大；连同 LIBERO 结果，验证了 RoLT 对多种机器人本体与命令类型的通用适用性。

### 表 5：数据增强对 LIBERO 成功率的影响

| 增强方式 | LIBERO 成功率 (%) |
|----------|-------------------|
| Image tile | 99.1 |
| Action label mask | 98.8 |
| Color jitter | 99.0 |
| **None (Ours)** | **99.1** |

图注要点：遵循 Goyal et al. (2025) 的设置检验三类增强，加入复杂的数据 / 标签增强没有明显收益。

### 表 6：plan-while-execute 对成功率的影响（RoboCasa-GR1）

| 方法 | 成功率 |
|------|--------|
| Ours | 58.5% |
| Ours + extra training | 57.0% |
| Ours (PWE, finetuned) | 61.0% |
| Ours (PWE, scratch) | 60.5% |

图注要点：PWE 指 plan-while-execute 版本。用相同设置但换成 plan-after-execute 数据做微调，结果显示仅靠额外微调并无性能增益，说明额外收益来自训练数据与预测模式的改变；从微调得来与从零训练的 PWE 模型成功率相近。

### 图 1–11 图注要点

| 图 | 要点 |
|----|------|
| 图 1 | RoLT 与 VLA 设计对照：特殊动作 token、动作头 / expert、纯文本动作三类范式的示意。 |
| 图 2 | RoLT 与其他 VLM/VLA 在 LIBERO 上的对比（含 π0.5 96.9、OpenVLA-OFT 97.1、MolmoAct2 97.2、Qwen-VLA-Instruct 97.9、UCAG-P 98.3、OFT (our setting) 98.3、VLA-0 92.0、VLA-0 ensemble 94.7、RoLT 99.1）。 |
| 图 3 | (a) RoLT 用标准 VLM 以纯文本预测动作，无需特殊动作 token 或动作头；(b) 已有 VLM 方法需要复杂数据 / 标签增强与集成预测却仍不及 VLA；RoLT 去掉全部复杂度，并在相同基座、训练数据与输入（OFT our setting）下超过 SOTA VLA。 |
| 图 4 | RoLT 流水线：给定图像与任务 prompt，用标准 VLM 以纯文本预测动作；不用稠密动作而用稀疏 RDP 点，既滤掉任务无关细节简化学习，又显著缩短输出长度。含动作文本样例（`close; 5 196 -2 223 0 15 0;` 等）与稠密 148 tokens / RDP 31 tokens 对比。 |
| 图 5 | 边执行边规划策略：把若干步（此处 2 步）的动作执行与规划重叠，使机器人空闲时间完全隐藏在重叠步里。 |
| 图 6 | RoLT 与 OFT 式 VLA 的成功率 / 速度对比，在 1×H100 上完成，OFT 也为公平比较开启 vLLM。未用 PWE 时 RoLT 在三个基准上已达约 15 Hz 实时速度且成功率更高；PWE 完全消除空闲时间、达到最大控制速率，并同时提升成功率。 |
| 图 7 | 各设计对准确率与输出长度的影响：2 时间步输入与 RDP 稀疏表示都大幅提升准确率，RDP 另把输出长度缩短约 5×；而在 2 时间步输入之上改用特殊动作 token，虽能缩短输出长度（1 个整数不必由多个数字位 token 表示），却严重降低准确率。 |
| 图 8 | RDP 阈值 $\tau$ 的影响（RoboTwin 2.0 用 1/4 训练预算做快速分析）：三个数据集上增大 $\tau$ 都持续改善性能直到最优值。结合图 7 中特殊动作 token 缩短输出却不提升成功率的结果，可见稀疏 RDP 动作的收益不在单纯缩短输出序列，而在训练时滤除与任务无关的细节。 |
| 图 9 | RDP 轨迹可视化：在 RoboTwin 2.0 与 RoboCasa-GR1 上各取一个真实单 chunk 样例，只画机器人的一个关节。RDP 可滤两类任务无关细节：左图为每个稠密动作点的精确位置，右图为抖动关节引入的动作噪声，使训练聚焦于真正导致任务完成的关键动作。 |
| 图 10 | 2 时间步历史帧间隔的影响：三个数据集上 2 时间步输入一致优于单帧，但成功率并不总随间隔先升后降；RoboTwin 2.0 上先降后升、2.0 s 后稳定。 |
| 图 11 | 速度优化：vLLM、streaming 与 DFlash 等无损加速已把规划期间空闲时间降到 100 ms 以下、在 LIBERO 达到 16.1 Hz 控制率；加入 PWE 进一步去掉全部剩余空闲时间，达到 20 Hz 最大控制速率。 |

---

> ⚠️ **翻译仅供学习参考，如有歧义以原文为准。**
