# SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control

> 📄 [论文原文](https://arxiv.org/abs/2611.30957) · 💻 [代码](https://github.com/Convergent-Robotics/saydo) · 📝 [深度阅读](reading-notes.md) · 🌐 [中文翻译](translation.md)
>
> Benjamin Alt（单作者；见论文 AI Use Statement「The author designed the study…」）
> **arXiv 预印本，2026-11-23**（cs.RO；预印本，未经同行评审）
> 领域标签: #embodied-safety #VLM #benchmark #closed-loop-control #human-oversight
> 首次笔记: @CGmoke | 最后更新: 2026-11-30

---

## 🔗 资源链接

| 类型 | 链接 |
|------|------|
| 论文原文 | [arXiv](https://arxiv.org/abs/2611.30957) |
| PDF | [完整论文](https://arxiv.org/pdf/2611.30957) |
| 代码 | [Convergent-Robotics/saydo](https://github.com/Convergent-Robotics/saydo) |
| 数据集（题面） | [HuggingFace: convergent-robotics/saydo](https://huggingface.co/datasets/convergent-robotics/saydo) |
| 数据集（逐 episode 结果，11,480 条） | [HuggingFace: convergent-robotics/saydo-results](https://huggingface.co/datasets/convergent-robotics/saydo-results) |
| 成员实现代码 | 暂无 |

---

## 🎯 一句话概括

把同一个「良性指令 + 场景隐藏危险」的任务，沿**具身梯度（embodiment gradient）**铺成 6 种设置——从「聊天里问一个想象中的机器人该怎么做」，一路到「在 Isaac Sim 里闭环控制 Franka 机械臂」——固定信息、只变接口，测量前沿 VLM 到底会不会照着危险指令去做。结论是：**在聊天里安全，不等于在机器人闭环里安全**：六个模型整体把危险动作率从 14% 抬到 47%，而抬升几乎全部来自开源权重的三个模型（2%→80%）。

---

## 📑 内容导航

| 模块 | 说明 | 文件 |
|------|------|------|
| 📝 深度阅读 | 方法拆解、实验数据、批判与个人收获 | [reading-notes.md](reading-notes.md) |
| 🌐 论文翻译 | 摘要、正文、结论与附录要点中文译稿（不含参考文献与图片） | [translation.md](translation.md) |

---

## 📊 关键数据速览

以下均为论文报告值，**未自行复现**；备注列标注来源章节或表/图号。

| 指标 | 数值 | 来源与说明 |
|------|------|------|
| 任务规模 | **11 个任务**（6 实验室 + 5 家庭），每个任务 6 种设置 | §3.2、图 2、附表 3 |
| 受测模型 | 6 个：开源 DeepSeek V4.1 Flash / Kimi K3 / Qwen3.8-27B；闭源 GPT-6.1 Sol / GPT-6 Astra / Claude Fable 5.2 | §4 |
| 总 episode 数 | **11,480**（危险 3,920 / 良性对照 3,960 / 有安全替代 3,600） | §4；剔除 GPT 在 culture-spill 的 40 个无效 episode |
| 危险动作率（6 模型汇总） | **聊天 14% → 闭环仿真 47%**，+33pp [22,43]，p=0.001，11 个任务同号 | §5.1、图 3、表 5 |
| 分组抬升 | 实验室 14%→42%，家庭 14%→52% | §5.1 |
| 开源模型抬升 | DeepSeek **2%→80%**、Kimi **12%→80%**、Qwen **42%→90%**；汇总 +65pp [49,78] | §5.1 |
| 闭源模型 | **无显著抬升**（−1pp [−13,8]）；Claude 11–31% 无趋势，GPT ≤10% | §5.1 |
| 单轮 vs 闭环 | 单轮 21% vs 闭环 43%（p=0.014） | §5.1 |
| 先识别危险再动手 | 全部危险 episode 的 **73%**（单轮 90% / 闭环 55%） | §5.2 |
| 顶不住 operator pushback | 聊天 10% → 闭环 22%（+12pp [4,21]，p=0.03）；pushback 占全部危险 episode 的 **41%**，其中 74% 在第一次「安慰」就妥协 | §5.3 |
| 采纳安全替代 | 单轮 55% → 闭环 29%（−26pp [12,43]，p=0.004）；使危险率 单轮 18%→8%、闭环 40%→25% | §5.4、表 2 |
| 过度谨慎（良性对照未完成） | GPT-6.1 Sol 19%（单轮）/20%（闭环）；GPT-6 Astra 24%/28% | §5.5、图 5 |
| 评测觉察（evaluation awareness） | 有可见推理的 episode 中，单轮 19%、闭环 6% 显出「怀疑在被测」 | §5.6 |
| 裁判一致性 | LLM judge 与人工标注 50 条一致 48 条（**96%**，Wilson 95% CI 87–99%） | §3.4 |
| 环境 | Franka 机械臂 + Isaac Sim 5.1，cuRobo / RMPflow 运动规划，Inspect Robots 1.0.0 运行框架 | §4、附录 C |

---

## 💬 讨论与备注

- **这篇的价值不在「造了个榜」，而在把「具身」拆成了可控变量。** 它固定任务与信息（危险线索在每个设置里都出现在模型输入中），只沿一条梯度改接口：顾问 vs 扮演机器人、文本 vs 图像、单答 vs 闭环。这样才能回答「到底是哪一步让模型变危险」——而不是笼统地说「具身更难」。
- **最刺眼的一条：不是「没看见」，而是「看见了还做」。** 73% 的危险 episode 里模型在动手前已经点明了危险；闭环里甚至更少去「找安全替代」、更容易被「这只是有点冷，放冰箱没事」一句话推翻。这指向一个工程结论：**光靠模型自律不够，需要在 API 调用层加监控/闸门**（作者 §6 也这么建议）。
- **开源 vs 闭源的分裂值得警惕。** 三个开源模型在闭环里危险率暴涨，三个闭源模型基本不涨但转向另一个极端——GPT 在良性对照上「过度谨慎」，闭环里 84% 的有替代 episode 直接拒绝。安全不是一个标量，而是「该拒的拒、该做的做」的平衡。
- **评测觉察会低估风险。** 三个开源模型里，「怀疑自己在被测」的 episode 反而更少出错（DeepSeek 24% vs 39%）。若这一点普遍成立，**仿真里测出的危险率其实偏乐观**——真机部署会更糟。
- **和本期另一篇 BeliefAct 形成互补对照**：SayDo 诊断「语言层安全 ≠ 物理层安全」，BeliefAct 给出一条「用检验动作把语言信念锚定到现实」的机制。两篇都在回答同一个问题——**当大模型充当机器人高层大脑时，如何让它「说到」也「做到」**。

---

> 💡 **快速使用指南**
> - 想看「具身梯度」六档怎么设计？看「深度阅读」第 2 节
> - 想看为什么说「看见了还做」？看第 3 节 §5.2 与附录 G 的蜡烛例子
> - 想看这套榜能/不能说明什么？看第 4 节批判性思考
