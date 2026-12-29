# RoLT: Robot Learning with Text

> 📄 [论文原文](https://arxiv.org/abs/2612.30082) · 💻 [代码](https://github.com/facebookresearch/RoLTDemo) · 📝 [深度阅读](reading-notes.md) · 🌐 [中文翻译](translation.md)
>
> Zhipeng Cai, Shugao Ma, Xitong Yang, Beibei Liu, Sizhe An, Robert Wang, Jakob Julian Engel（Meta），共 7 位作者
> **arXiv 技术报告，2026-12-18**（cs.RO, cs.AI；预印本，未经同行评审）
> 领域标签: #robot-learning-with-text #rdp-sparse-action #vla-alternative #standard-vlm #plan-while-execute #real-time-control #system1
> 首次笔记: @CGmoke | 最后更新: 2026-12-29

---

## 🔗 资源链接

| 类型 | 链接 |
|------|------|
| 论文原文 | [arXiv:2612.30082](https://arxiv.org/abs/2612.30082) |
| PDF | [完整技术报告](https://arxiv.org/pdf/2612.30082) |
| HTML 全文 | [arXiv HTML](https://arxiv.org/html/2612.30082v1) |
| 代码与模型（官方） | [facebookresearch/RoLTDemo](https://github.com/facebookresearch/RoLTDemo) |
| 演示视频 | [YouTube](https://www.youtube.com/watch?v=AamgHl1xWpY) |
| 中文解读 | [新智元 / 腾讯新闻，2026-12-28](https://news.qq.com/rain/a/20261228A07C7J00) |
| 成员实现代码 | _待补充_ |
| 项目主页 | _待补充_ |

---

## 🎯 一句话概括

不新增任何动作专家、特殊 token 或数据增强，只做两件减法与一件加法——用 **Ramer–Douglas–Peucker（RDP）稀疏关键点**把稠密动作轨迹压成带误差界的关键帧（输出长度缩短 5×+）、用 **2 时间步视觉输入**补上历史、再用 **plan-while-execute** 把规划等待藏进上一 chunk 的执行里——就让标准 VLM + 纯文本动作输出在 LIBERO / RoboTwin 2.0 / RoboCasa-GR1 上达到 99.1% / 88.9% / 61.0%，首次在相同 backbone、相同训练数据、相同输入下超过 SOTA VLA，并把控制速率推到 15–20 Hz 的硬件上限。

---

## 📑 内容导航

| 模块 | 说明 | 文件 |
|------|------|------|
| 📝 深度阅读 | 三个「反共识」发现、RDP 机制拆解、消融证据链、批判与收获 | [reading-notes.md](reading-notes.md) |
| 🌐 论文翻译 | 原文摘要（英文保留）+ §1–§5 全文中译 + 附录要点（表 1–6、图 1–11 图注；不含参考文献与图片） | [translation.md](translation.md) |

---

## 📊 关键数据速览

以下均为论文报告值，**未自行复现**；备注列标注来源表/图/章节。主 backbone 为 Qwen3.5-4B，无 co-training、无机器人预训练。

| 指标 | 数值 | 来源与说明 |
|------|------|------|
| 基座 / 参数量 | Qwen3.5-4B（0.8B 对照用 Qwen3.5-0.8B） | §4 Implementation、表 3 |
| 动作输出形式 | 纯文本整数命令（旋转 °、平移 mm、`open/close`），`=` 表示与上一步相同 | §3.1、图 4 |
| 稀疏表示 | RDP 关键点 + 线性插值；误差界 $\tau$：LIBERO 25mm/12.5°、RoboTwin 2.0 1°、RoboCasa-GR1 8° | 表 1、§3.1 |
| 输出长度 | RDP 缩短约 **5×**（148 tokens → 31 tokens 的示例见媒体解读图） | 图 7、图 4 |
| 视觉输入 | 2 时间步，帧间隔 0.2s / 2.0s / 0.2s | 表 1、图 10 |
| 训练预算 | LIBERO 5000 步（7 epoch）、RoboTwin 2.0 95000 步（1 epoch）、RoboCasa-GR1 23516 步（1 epoch） | 表 1；StarVLA 需 23/4.4/4.3 epoch |
| 训练硬件 | 4–8 × GB300 GPU；Muon 优化器、cosine LR、BF16、Flash Attention 2、FSDP2 | §4 Implementation |
| **LIBERO 平均成功率** | **99.1%**（Spatial 99.6 / Object 100.0 / Goal 98.2 / Long 98.6） | 表 3；plan-while-execute 版同为 99.1% |
| LIBERO 公平对照 | OFT + 同 backbone 97.8% → OFT + 同 setting（含 2 时间步）98.3%；最强 VLA UCAG-P 98.3% | 表 3 |
| LIBERO VLM 对照 | VLA-0 92.0% / VLA-0 + AE 94.7% / EASG 83.3%；**Ours (0.8B) 98.1% vs EASG 83.3%** | 表 3、§4.1 |
| RoboTwin 2.0 | **88.2% clean / 88.0% random**；plan-while-execute **89.3% / 88.4%** | 表 4 |
| RoboCasa-GR1 | **58.5%** → plan-while-execute **61.0%**（OFT + our setting 51.2%；最强 VLA UCAG-P 62.0%） | 表 4、§4.1 |
| 组件消融（LIBERO） | 基线 94.0% → +2 时间步输入 95.6% → +RDP **99.1%**；改用特殊 action token 反而跌到 92.8% | 图 7、§4.2 |
| 数据增强消融 | Image tile 99.1 / Action label mask 98.8 / Color jitter 99.0 / **None (Ours) 99.1** | 表 5 |
| RDP 阈值 | 三个数据集上 $\tau$ 增大均先升后降，存在最优值；收益**不来自**缩短序列而来自滤掉任务无关细节 | 图 8、§4.2 |
| PWE 增益归因 | 58.5% → 61.0%；仅延长训练（同量、plan-after-execute 数据）反而 57.0%；PWE from scratch 60.5% | 表 6、§4.2 |
| 速度分解 | vLLM + streaming 14.5 Hz（空闲 151 ms）→ +DFlash 98 ms / 16.1 Hz → +PWE **20 Hz（零空闲）** | 图 11、§3.2、§4.2 |
| 速度对比硬件 | 1 × H100；OFT 基线同样开启 vLLM 以公平对比 | 图 6 |

---

## 💬 讨论与备注

- **这篇是仓库里第一张「反 VLA」卡片。** 03 方向此前 RT-2 / OpenVLA 是特殊动作 token 路线的奠基与开源化，EgoX、Lento 1.0 分别从跨本体与 System-2 接口侧扩展；RoLT 直接把 RT-2 与 OpenVLA 列为「被超越的对照面」——§2 明说 RT 系列预留 256 个 token 表示离散动作空间、FAST tokenizer 用 DCT 压缩，而近期工作（StarVLA、Kim et al. 2025b）已发现离散 token 常不如连续动作专家。RoLT 的结论更狠：连「连续 vs 离散」这个争论本身都可能问错了，真正的问题是**标签里有没有任务无关的细节**。
- **最有价值的是「两处证伪」的设计。** 图 7 里特殊 action token 也能把输出长度压下来（因为 Qwen3.5 每个数字位占一个 token），但成功率从 95.6% 掉到 92.8%；图 8 里 $\tau$ 增大到最优点前单调改善。两条合起来排除了「RDP 有效只是因为序列更短」这一最省事的解释，把机制锁到「滤除任务无关细节、简化训练信号」上。这种可证伪性比多报几个 SOTA 数字更值得记。
- **与 Lento 1.0（本方向上一张卡）恰好构成一组对照实验。** Lento 的论点是「接口复杂度存在倒 U 型、小模型需要窄接口」，做法是用 5 个语义原语把大模型与机器人解耦（System-2 RUA）；RoLT 的论点是「动作不是文字表达不了的特殊模态」，做法是把接口压到不能再压的纯文本整数（System-1）。两者都从「减法」中得到收益，且都强调与标准 VLM 训练兼容；但一个减的是**工具/原语的数量**，一个减的是**动作标签的冗余度**。§1 明确说 RoLT 与 agentic 路线正交，这正好把两条路线的边界划清楚了。
- **「机器人学习不必是与 VLM 预训练分离的独立阶段」是全文最重的一句。** 若成立，意味着 VLA 那套动作头 / flow expert 的额外架构与损失不再是必要条件，机器人数据可以直接混进 VLM 的 mix-data SFT。作者在 §4.2 给出的旁证是训练预算：RoLT 只需 7/1/1 epoch，而 StarVLA 需要 23/4.4/4.3 epoch，猜测原因是动作头要从零训起。
- **需要打折的地方**：全部结果来自三个仿真基准（LIBERO / RoboTwin 2.0 / RoboCasa-GR1），没有真机实验、没有 sim-to-real 验证；Qwen3.5-4B 在 LIBERO 上 99.1% 已接近基准饱和，区分度有限；RDP 的 $\tau$ 是按动作空间人工设定的（mm/° 混合），换本体与换控制格式都要重调；plan-while-execute 要用对应格式数据再微调 0.3× 预算，并非纯推理期技巧。媒体解读里「VLA RIP」「不同本体真机通用」的说法超出了论文自己给的证据。
- **与仓库其他卡片的连接**：05-manipulation 的 Force2Act（力觉闭环）、14-rl-adaptive-control 的 ODE Policy（用动作动力学而非动作本身做监督）都在做「动作表示该是什么」这道题，只是答案分别是力/触觉与动力学；11-sim-to-real 的 PEAR/RURL、12-safety 的 SayDo 则呼应了「闭环数据/闭环评测比开环示范更值钱」这条贯穿多期的线索。

---

> 💡 **快速使用指南**
> - 想看中文版？看「论文翻译」
> - 想快速了解论文核心？看「深度阅读」
> - 想看读后的思考与收获？看「深度阅读」的个人收获部分
