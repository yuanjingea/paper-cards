# 深度阅读：Emo-H2A: Driving a Facial Robot Directly from LLM Hidden States at Token Rate

> 📄 对应论文：[Emo-H2A: Driving a Facial Robot Directly from LLM Hidden States at Token Rate](https://arxiv.org/abs/2611.23932)
> 整理者：@zeng417
> 最后更新：2026-12-29

---

## 1. 问题与动机

面对面说话时，人不会把「说了什么」和「脸上的表情」分开感知。已经有大自由度表情机器人（Emo 的 26 作动器、Ameca 上的 X2C 30 通道）能做出很自然的机械动作，LLM 也能把话讲得很流畅，但两者放在一起就**不同步**：机器人说话时脸上挂着一个和这句话语义无关的表情。

论文把这个不同步归因于一个架构选择——**把情绪当成外在标签（extrinsic label）**：

| 现状做法 | 代表工作 | 卡在哪 |
|---------|---------|-------|
| 回复整段生成完之后，让 LLM 打一个离散情绪标签，播放对应预设 | Mishra 等、FurChat、SAFE、Nadine | 标签只在**整轮回复结束后**才可用；一句话从同情开头、以鼓励结尾，被压成一个标签 |
| 用结构化提示让模型输出更细的关键帧 / 强度调度 | Expressive Furhat、Xpress | 粒度变细了，但需要复杂提示设计 + 额外解析 pass，**推理延迟上升** |
| 视觉模仿：看人脸 → 生成电机指令 | Emo、X2C | 动作像，但驱动信号来自**外部视觉**，与对话语义无关 |

于是形成一个两难：要么低延迟但粗粒度（标签），要么细粒度但高延迟（多段脚本）。此外，离散类别只会对应几个静态马达模板，无法表达现代 LLM 语言里那些细腻的句内转折。

论文的反向线索来自可解释性研究：LLM 残差流里存在**线性的情感几何**——Tigges 等能取出线性情感方向，Reichman 等发现跨层情绪流形并可在不改变表面语义的情况下做 steering。既然情感已经编码在隐空间里，那就不该在生成完之后再去"问"模型一遍，而应该在生成过程中**直接读**。

> 一句话：问题不是"情感识别不够准"，而是"读取时机和读取位置都不对"。

---

## 2. 核心方法

整套方法遵守三条原则：**Expression-Rich**（连续表情空间）、**Token-Level**（按 token 频率更新脸部）、**Direct-Readout**（一次投影出指令，不插入会引入延迟的推理步骤）。

### 2.1 第一步：用输出词表造三条情感轴（离线、免训练）

设 unembedding 矩阵 $\mathbf{W}_{\text{out}} \in \mathbb{R}^{|\mathcal{V}|\times d}$（$|\mathcal{V}|$ 词表大小，$d$ 隐维）。对每个维度 $k \in \{V, A, D\}$，从 **NRC-VAD 词典**里按该维度的极端程度排序，取正负两端各 $N$ 个词（默认 $N=50$），**只保留分词器能编成单 token 的词**，得到极词簇 $\mathcal{C}^{+}_{k}$、$\mathcal{C}^{-}_{k}$。每簇取 $\mathbf{W}_{\text{out}}$ 对应行的均值作为质心：

$$
\bar{\mathbf{e}}_{\mathcal{C}^{*}_{k}} = \frac{1}{|\mathcal{C}^{*}_{k}|}\sum_{w \in \mathcal{C}^{*}_{k}} \left(\mathbf{W}_{\text{out}}\right)_{\text{id}(w)} \tag{1}
$$

情感轴就是两质心之差再归一化：

$$
\mathbf{v}_{k} = \frac{\bar{\mathbf{e}}_{\mathcal{C}^{+}_{k}} - \bar{\mathbf{e}}_{\mathcal{C}^{-}_{k}}}{\left\| \bar{\mathbf{e}}_{\mathcal{C}^{+}_{k}} - \bar{\mathbf{e}}_{\mathcal{C}^{-}_{k}} \right\|_{2}} \tag{2}
$$

**怎么理解这一步**：`W_out` 的每一行可以看作"模型要说出这个词时输出的方向"。最正情感的词和最负情感的词的输出方向之差，就近似是"情感从负到正"这条轴。好处是**完全不用训练**——不训情绪分类器、不微调 LLM、也不需要标注语料做线性探针，只需要一份人类情感词典加一个现成的 `W_out`。换模型时只要换极词、重建一次轴。

轴定方向，但**尺度**随模型变。所以还有一次性的 `AdaptiveScaler`：用一小批词典词组成的句子拟合每维一组仿射参数 $(s_{k}, b_{k})$，把投影值对齐到词典的 $[-1,1]$ 区间。这组句子和参数**只用一次，离线算完就固定**。

### 2.2 第二步：逐 token 读出 VAD 坐标

解码到第 $t$ 步，取**最后一层、最后一个位置**的 hidden state $\mathbf{h}_{t} \in \mathbb{R}^{d}$——它正是刚生成那个 token 的上下文表示。先 L2 归一化消除不同位置的 norm 漂移，再投影到三条轴并裁剪：

$$
\hat{\mathbf{h}}_{t} = \frac{\mathbf{h}_{t}}{\|\mathbf{h}_{t}\|_{2}}, \qquad
\tilde{z}_{t,k} = \mathrm{clip}\left(s_{k}\,\mathbf{v}_{k}^{\top}\hat{\mathbf{h}}_{t} + b_{k},\,-1,\,1\right),\quad k \in \{V,A,D\} \tag{3}
$$

于是得到一条**随解码推进的连续 VAD 轨迹** $\{\tilde{\mathbf{z}}_{t}\}$，**第一个 token 就有值**。开销只是三个点积（hidden state 前向时已经算好了），加上后续表情混合与平滑，控制路径 **0.7 ms/token**（不含 LLM 前向）。

### 2.3 第三步：VAD → 表情混合 → 29 路舵机

这里刻意**不在 VAD 空间直接标定每个舵机**（成本高，且映射被某一种关节布局绑死），而是绕一层"基本表情空间"：

1. **FKCN 模糊映射**：13 个模糊原型 $\{(\mathbf{c}_{j}, \mathbf{w}_{j})\}_{j=1}^{13}$，$\mathbf{c}_{j}$ 是 VA 平面坐标（按 Russell 环形模型分布，每类情绪占一块特征区域），$\mathbf{w}_{j} \in \{0,1\}^{7}$ 是 7 类基本表情（neutral / happiness / surprise / fear / sadness / disgust / anger）的 one-hot，同一类可以有多个原型。给定 $\mathbf{p}_{t}=(\tilde{z}_{t,V},\tilde{z}_{t,A})$，用反距离归一化求隶属度，输出混合权重：

$$
\boldsymbol{\omega}_{t} = \sum_{j=1}^{P}\mu_{tj}\,\mathbf{w}_{j} \in \Delta^{6} \tag{4}
$$

   与最近邻硬分类不同，这个映射在 VA 平面上**连续**：落在两个原型之间的点会得到若干表情的软混合，而不是硬跳变。**只用 valence + arousal**：dominance 在面部判读上的评分者一致性最低、方差贡献也小（引 Bradley & Lang 1994、Sutton 2019、Mehrabian 1969），所以它**保留在读数里，不进入舵机指令**。

2. **硬件融合**：每个基本表情有一份离线标定的 29 维预设 $\mathbf{p}^{(m)} \in [0,1]^{29}$。运行时按权重线性融合：

$$
\mathbf{f}_{t} = \sum_{m=1}^{7}\omega_{t,m}\,\mathbf{p}^{(m)}, \qquad \mathbf{f}_{t} \leftarrow \mathrm{clip}(\mathbf{f}_{t}, 0, 1) \tag{5}
$$

   再逐通道转伺服角，经串口下发；同时做 **EMA 平滑 + 帧率限幅**，压掉逐 token 抖动、匹配舵机动力学。

因为融合发生在**预设权重空间**，投影和 FKCN 从不直接接触 29 个通道——这一点对工程很友好：换一台脸，只要重标 7 个预设，上层管线不用动。

---

## 3. 关键结果

三个实验问题：Q1 物理脸能否复现逐 token 读出的情感轨迹？Q2 表情能早多少？Q3 读出来的是"情境"还是"字面词义"？

### 3.1 句内跟踪（图 4、§IV-B1）

设置：Qwen2.5-0.5B 一次性生成 20 条回复，固定相机位姿、五个条件对比，外部用 **Py-Feat** 独立读脸（在 40 段 turn-level 静态片段上拟合一条逐维线性映射把 Py-Feat 读数搬到命令尺度，然后**冻结**）。事件级指标：2 s 滑窗内命令效价变化 >0.3（或唤醒 >0.2）记一个事件，相机读数同向变化记命中，随机水平 50%。

| 条件 | valence 方向一致性 | arousal 方向一致性 | 说明 |
|------|------|------|------|
| **EmoManifold** | **87.5%**（CI [76.7, 96.0]，p<10⁻⁴） | **69.6%**（CI [56.8, 81.7]，p=0.001） | 逐 token 更新 |
| Mishra 等 | 37.2%–49.4% 区间内 | 34.0%–58.8% 区间内 | 整轮一个类别 |
| Xpress-Turn | 同上区间 | 同上区间 | 整轮一个类别 + 强度 |
| Xpress-Story | 49.4%（CI [31.3, 66.2]） | — | 段边界换预设 |
| 打乱顺序对照 | 回落到随机 | 回落到随机 | 保留幅度、去掉时序 |

两点值得注意：① **Xpress-Story 是最有信息量的基线**——它确实在回复中途换表情，但效价一致性仍只有 49.4%，说明"变化"必须落在**命令真正转折的位置**上，否则等于噪声；② 打乱顺序的对照保留所有命令幅度却掉回随机，说明跟踪能力来自**时序**而不是幅度分布。R² 增益（相对整轮静态表情）valence **+21.8 pp**、arousal **+18.9 pp**，Xpress-Story 只有 +7.5 / +5.9 pp；循环移位替代检验 Fisher 合并 **p<10⁻²³**。

### 3.2 时延（表 I、表 II、§IV-B2）

| 系统 | 首次表情更新 | 表情来源 / 更新粒度 |
|------|------|------|
| **EmoManifold** | **0.96±0.19 s** | hidden state / 逐 token |
| Mishra 等 | 10.2±4.3 s（GPT-4o-mini）/ 9.9±4.0 s（本地） | 标签 / 整轮 |
| Xpress-Turn | 9.9±3.8 s / 26.5±5.7 s | 标签 / 整轮 |
| Xpress-Story | 19.5±6.1 s / 93.5±39.6 s | 关键帧 / 段 |

0.96 s 是**含 LLM 前向**的端到端首次更新（机载 Intel N100、无独立 GPU），而 turn-level 基线必须等回复生成完再查一次标签。逐 token 控制本身只加 0.7 ms。

### 3.3 读的是情境，不只是字面词义（图 7、§IV-D）

用 iSarcasmEval SubTask C 构造 200 组上下文三元组，每组是"一句可观察的处境 + 一句引语"：

- **S（反讽）**：不利处境 + 字面正面的引语
- **P（真诚正面）**：有利处境 + **逐词相同**的正面引语
- **N（字面负面）**：不利处境 + 字面负面的引语

结果：S 与 N 的句级效价 **81.5%** 的配对差异小于 0.15（说明读数并非简单按字面极性走），而 S 显著低于 P（**ΔV=−0.19**，Wilcoxon n=200，p<10⁻¹¹）；只看那个在两个条件下**位置与写法完全相同**的锚定正面关键词（如 "well"），反讽语境下它的 token 级效价平均低 **0.22**，同时 arousal +0.08、dominance −0.07——与"言语反讽的评价性下移"一致。Llama-3.2-3B 复现同向结果（句级 −0.20、关键词 −0.16）。

### 3.4 情感轴本身可靠吗（表 III、图 5、图 6、§IV-C）

300 个留出的 NRC-VAD 单 token 词（每维 100 个），比较投影读数与人类词典评分的 Spearman 相关，$N=50$：

| 模型 | ρ_V | ρ_A | ρ_D |
|------|------|------|------|
| Gemma-2-2B | 0.802 | 0.650 | 0.598 |
| Llama-3.2-3B | 0.800 | 0.828 | 0.708 |
| Mistral-7B-v0.3 | 0.794 | 0.788 | 0.567 |
| Qwen2.5-7B | 0.755 | 0.792 | 0.648 |
| Llama-3.1-8B | 0.773 | 0.788 | 0.697 |
| **Qwen2.5-0.5B（部署）** | **0.837** | 0.665 | 0.663 |

极词数 $N$ 从 10 扫到 80：小 $N$ 时三维都不稳，$N\approx50$ 之后饱和（图 5），于是定 $N=50$。用**中文极词**在 Qwen2.5-0.5B 上重建轴仍然可用（ρV=0.823、ρA=0.803、ρD=0.702）。正交性与跨语言一致性：英文极词建轴后，把五种语言的情感近义词簇投影进去，Qwen 上 $\lvert\cos\rvert\le0.194$、簇内聚度 **0.913**（随机三维正交基 0.410）；Llama-3.2-3B 上 $\lvert\cos\rvert\le0.158$、内聚度 **0.963**（随机 0.365）；用中文极词重建也落在同一范围。

### 3.5 显示链路鲁棒性与人类评估（§IV-E、§IV-F）

- **回放校验**：把 20 条命令轨迹重新灌进管线、按帧读回 VA 平面，默认参数（α=0.6、P=13）得 valence 84.4% / arousal 67.7%，与相机实测（87.5% / 69.6%）接近，说明回放可以当物理执行的代理；打乱顺序后跌到 44–48% / 40–45%。参数扫描 9 组（α∈{0.3,0.6,0.9} × P∈{13, 7, 7}）valence 稳定在 75%–87%、arousal 68%–74%。
- **人工评估**（20 人、每人 10 题、无声视频，先给整句文字再看视频）：表情识别 **85.5%** vs 手工调参静态参考 **90.5%**（Wilcoxon p=0.013），且混淆模式相同（fear–surprise、sadness–disgust，源于机械结构）；三选一偏好里，**83.5%** 的试次选动态 token 级表情，乱序对照 11.5%、静态表情 5.0%，**每一位受试者**都偏好 EmoManifold（单侧 Wilcoxon p<10⁻⁶）。

---

## 4. 批判性思考

**① 评测的金标准是它自己的命令轨迹。** 方向一致性的"真值"是 EmoManifold 自己下发的 token 级命令，其它四个条件被拿来对齐这条轨迹。这测的是"**物理脸能不能复现命令**"以及"人喜不喜欢"，而**不是**"情感判读是否更准确"。反过来，Xpress-Story 被判 49.4% 也可能部分是度量方式造成的（它的变化点不一定落在命令的事件窗口里）。论文没有做独立的情感标注真值，这是一个明显的空缺。

**② Py-Feat 的域差距 + 校准集污染嫌疑。** Py-Feat 在人脸上训练，搬到硅胶机器人脸上靠 40 段静态片段拟合的线性映射来对齐尺度，而这段片段恰好来自两个 turn-level 基线（Mishra 等、Xpress-Turn）。也就是说，**评测器是用部分被评测对象的数据校准的**。误差方向没有被量化。

**③ 闭环只跑了一个骨干。** 硬件实验与人类研究都只用 Qwen2.5-0.5B。有意思的是，0.5B 的效价轴 ρ_V 最高（0.837）而唤醒轴 ρ_A 最低（0.665）——"小模型效价轴更干净"这个现象论文没有解释，可能与分词/词表有关。

**④ "把内部状态直接外化"在真实交互里往往是错的。** 人类会抑制、淡化、延迟表情。论文自己在讨论里提了这一点，并计划在投影与作动之间加一个轻量调节层（增益限制、时间保持、显式关断），但**尚未实现**。从"情感是内生的"到"情感是可调节的"，中间缺的正是这一层——这也正是这张卡片放在 15 方向（而非 13 方向）的原因：它触到了"内部状态 ≠ 对外表达"这个意识/情感研究里的核心区分。

**⑤ 方法的前提条件不轻。** 它假设隐空间里存在**线性、可跨层泛化**的 VAD 几何，且极词必须能被分词成单 token。对低资源语言、对经过重度 RLHF 改造的模型、以及对不同 tokenizer 的模型，这种几何是否还成立，6 个开源模型的证据并不足以支撑。

**⑥ 机械上限是结构性的。** 29 DoF + 7 个预设 + 只用 VA 两维 → 相邻情绪（fear–surprise、sadness–disgust）的混淆不是调参能解决的，人类研究里 85.5% vs 90.5% 的差距也主要来自这里。

---

## 5. 个人收获

**"内生 vs 外生"是一个可以到处套用的架构判据。** 本文的核心不是"表情更连续"，而是换了一个读取位置：不要等输出渲染完再去推断属性，先问"这个属性是不是已经在 hidden state 里了"。同样的问法可以套到置信度、语气、共情程度、甚至安全判定上——和 12 方向 [SayDo](../../12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/) 那种"输出完成后再做审查/拦截"的后置式安全形成鲜明对照。

**免训练造轴这个套路很值得偷。** 用 `W_out`（模型自己输出词的坐标系）+ 一份人类情感词典（NRC-VAD）来定义方向，跨模型/跨语言只需要换极词。相比"训一个线性探针（要标注语料）"或"用提示词要一个标量（要额外推理、还污染上下文）"，它在**成本与可迁移性**上都更优。这套构造法本质上是把"人类量表的语义轴"翻译成"模型输出空间的几何轴"。

**时延是交互体验的一等公民。** 0.96 s 与 9.9 s 的差别不是"更快"，而是"能不能在句子还没说完时就开始表达"。前者是共情，后者是表演。论文的人类偏好结果（83.5%）说明观察者确实能分辨这两件事。

**和仓库里另一张卡的对称关系。** 13 方向的 [LinkAgent 1.0](../../13-dialogue-interaction/linkagent-10-bridging-continuous-human-robot-interaction-and-long-horizon-embodied-task-execution/) 用 `task ID` 把"对话流"与"任务执行流"绑定；本文用 **token 时间轴**把"语言流"与"表情流"绑定。两条路线都在解决同一类问题：**给两个不同速率的过程找一个共享时钟**。

**读评测时先看金标准怎么来的。** 这张卡最实用的方法论收获是：看到"方向一致性 87.5%"这种漂亮数字，先追问真值定义。这里真值是自己下发的命令，所以结论应表述为"作动保真度高"，而不是"情感表达更准确"——两者差别很大。

---

## 6. 延伸阅读（可选）

- **Reichman, Avsian, Heck.** *Emotions Where Art Thou: Understanding and Characterizing the Emotional Latent Space of Large Language Models.* ICLR 2026（arXiv:2510.22042）—— 跨层情绪流形与 latent steering，本文方法的思想来源之一。
- **Tigges et al.** *Language Models Linearly Represent Sentiment.* BlackboxNLP 2024 —— 用对比句对从残差流取线性情感方向。
- **Antony, Stiber, Huang.** *Xpress: A System for Dynamic, Context-Aware Robot Facial Expressions using Language Models.* HRI 2025 —— 本文最强的 turn/segment 级基线。
- **Hu, Chen, Lin et al.** *Human–robot facial coexpression.* Science Robotics 9(88), 2024 —— Emo，26 作动器的视觉共表达。
- **Li et al.** *X2C*（arXiv:2505.11146, 2025）—— Ameca 上 30 通道连续人脸模仿数据集。
- **Han, Lin, Song.** *A Design for Smooth Transition of Robotic Emotional States.* IEEE ARSO 2010 —— FKCN 模糊原型到表情权重的原始出处。
- **Mohammad.** *Obtaining Reliable Human Ratings of Valence, Arousal, and Dominance for 20,000 English Words.* ACL 2018 —— NRC-VAD 词典。
- 仓库内对照：[LinkAgent 1.0](../../13-dialogue-interaction/linkagent-10-bridging-continuous-human-robot-interaction-and-long-horizon-embodied-task-execution/)（对话↔任务绑定）、[SayDo](../../12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/)（闭环下的后置安全审查）。
