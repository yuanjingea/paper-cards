# LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution

> 📄 [论文原文](https://arxiv.org/abs/2612.22771) · 📝 [深度阅读](reading-notes.md) · 🌐 [中文翻译](translation.md)
>
> AGIBOT（智元机器人），共 26 位作者
> **arXiv 技术报告，2026-12-14**（cs.RO；AGIBOT Technical Report，预印本，未经同行评审）
> 领域标签: #embodied-agent #multi-user-interaction #topic-resumption #task-graph #voice-agent #humanoid-deployment
> 首次笔记: @kingdream-cn | 最后更新: 2026-12-17

---

## 🔗 资源链接

| 类型 | 链接 |
|------|------|
| 论文原文 | [arXiv:2612.22771](https://arxiv.org/abs/2612.22771) |
| PDF | [完整技术报告](https://arxiv.org/pdf/2612.22771)（22 页、11 张图） |
| HTML 全文 | [arXiv HTML（实验版）](https://arxiv.org/html/2612.22771v1) |
| 代码 | 论文未给出代码仓库 |
| 成员实现代码 | 暂无 |
| 项目主页 | 暂无 |
| 解读视频 | 暂无 |

---

## 🎯 一句话概括

把「多用户连续对话」和「长程物理任务执行」接成一条**双向闭环**：Omni Agent 用 $(用户, 话题, 任务)$ 三元组绑定说话人归属、话题状态与播放进度，Task Agent 用可渐进展开的层次任务图配合 Vision / Memory Agent 与 Dual-Evidence Verifier 动态重规划、并让执行反馈回流到对话；在 6 个基准上总体领先强基线（含作者自建的 ServiceFlowBench），最后在 AgiBot A3 Ultra 人形机器人上完成酒店接待与鲸豚展馆导览的真机部署。

---

## 📑 内容导航

| 模块 | 说明 | 文件 |
|------|------|------|
| 📝 深度阅读 | 四层架构、六组基准、架构消融、批判与个人收获 | [reading-notes.md](reading-notes.md) |
| 🌐 论文翻译 | 全文中文翻译，**待后续分章节补充**（贡献指南允许先交 README + 深度阅读） | [translation.md](translation.md) |

---

## 📊 关键数据速览

以下均为论文报告值，**未自行复现**；备注列标注来源表 / 图 / 章节。六个基准分别是 FDB v3、RealTalk-CN、τ²-Bench Voice、VitaBench、ServiceFlowBench、TARSphere-Bench。

| 指标 | 数值 | 来源与说明 |
|------|------|------|
| 模型配置 | Omni Agent 基座 **WITA-Omni**（AgiBot 具身原生全模态模型）；Task Agent / Verifier / Memory Agent / 用户模拟器统一用 **DeepSeek-V4.1-Flash**；架构消融改用 **Qwen3.8-27B** | §6 General settings、表 6 说明 |
| 交互响应时延 | Omni Agent 首音频时间 **TTFA < 500 ms**；Task Agent 做深度多步规划（数秒级） | 表 6 说明、§6.2.2 |
| FDB v3 双说话人四指标均分 | **79.12%** vs Gemini Live **74.02%**（+5.10pp）；UTC 78.00 vs 72.00，Pass@1 72.00 vs 65.50，Arg. 75.83 vs 70.42，Tool F1 90.63 vs 88.16 | 表 2、§6.1.2；Avg. 为四指标等权均值 |
| FDB v3 单说话人均分 | 77.28% vs Gemini Live 73.85%（+1.85pp）；UTC 76.00 vs 74.00 | 表 2；说明增益主要来自多说话人并发 |
| RealTalk-CN 话题恢复 | timing recall **85.00%** vs Qwen3.8 Omni Flash Realtime 51.80%（+33.20pp）；precision 89.80 vs 71.80；回复质量 2.20/3 vs 1.88 | 表 3、§6.1.2、图 6 |
| 话题插件消融 | 去掉 Topic Plugin 换成对话摘要：recall 34.70（-50.30pp）、precision 67.50、质量 1.45 | 表 3、§6.1.2 |
| τ²-Bench Voice + VitaBench | 五域平均任务成功率 **58.11%** vs 最强集成基线 Qwen-Audio-Agent **52.14%**（+5.97pp）；Retail 75.44 / Airline 88.00 / Delivery 55.45 / In-store 31.39 / OTA 40.28，5 域中 4 域第一（OTA 落后 GPT-Live 42.36） | 表 4、§6.2.2 |
| ServiceFlowBench（作者自建） | 平均 **32.74%** vs GPT-Live 与 Qwen-Audio-Agent 并列的 23.72%（+9.02pp），12 个场景–条件中 9 项第一；3 个开源业务系统 × 4 条件 × 150 通对话 = 1,800 通 | 表 5、§6.2.1、§6.2.2 |
| 架构消融（mean pass¹） | Omni Agent only **25.81%** → +Verifier 平均 +14.87pp → Task Agent only **49.09%** → 完整 LinkAgent **51.35%**（比 Task Agent +2.25pp，五域 pass¹/pass² 全胜） | 表 6、图 7、§6.2.2；`passᵏ` 为 k 次独立试验全部成功的比例 |
| TARSphere-Bench · Navigate-and-Report | 平均 Progress **65.90%**、Success **31.67%**，超过 PhyAgentOS 5.52 / 2.78pp（后者 Success 28.89%）；Base 条件 73.10% / 46.70% | 表 7、§6.3.2、图 8(a) |
| TARSphere-Bench · Fetch-and-Deliver | 平均 Progress **66.30%**、Success **36.11%**，超过 PhyAgentOS 9.32 / 7.78pp（后者 Success 28.33%）；Base 条件 68.60% / 43.30%，六个条件成功率全部领先或并列第一 | 表 8、§6.3.2、图 8(b) |
| 决策成本与物理安全 | 每次决策 **8.80k / 9.00k** tokens（TARSphere 为 8.70k / 9.00k，OpenClaw 达 170.10k / 164.60k）；每集 59.80 / 75.90 次决策；跌倒率 **6.10% / 3.10%**，基线为 16.10–23.40% / 12.80–23.50% | 图 9、§6.3.2 |
| 基准规模 | TARSphere-Bench：30 个室内场景、360 集、两类长程任务 × 6 个条件（Base / PR / DA / TU / HC / IU），每条件 30 集 | §6.3.1 |
| 真机部署 | **AgiBot A3 Ultra** 人形机器人；酒店接待（两位客人交错请求、修改入住天数）、鲸豚展馆导览（游客中途离开 → 服务第二组 → 从中断点续讲） | §6.4、图 10、图 11 |

---

## 💬 讨论与备注

- **为什么放在 13 方向**：13 的定义是「自然语言驱动的多模态人机交互」，而本文的两大主角正是交互层（Omni Agent：说话人归属、话题恢复）与任务执行层（Task Agent：长程规划），并用 task ID 把二者绑定。仓库已有 21 张卡片里，03 方向的 RT-2 / OpenVLA / EgoX / Lento 1.0 都在解决「语言/像素 → 动作」，没有一张处理「多人、跨话题、可打断的连续对话」，因此不构成重复。
- **它把「状态」而不是「模型」当成第一性问题**：论文 Table 1 用 8 个能力维度给四类系统（omni 对话 / 语音–任务集成 / 通用 agent / 具身 agent）打分，结论是每一类都只覆盖一部分。LinkAgent 的差异化不在换了更大的模型，而在显式维护三类状态（topic / execution / goal completion）并让它们双向同步。
- **「工具调用成功 ≠ 目标达成」是全文最值得带走的一句**：Dual-Evidence Verifier 要求语义证据（任务记录、参数、skill receipt）与环境证据（视觉观测、机器人状态）同时确认，才允许推进任务图。这与仓库 12 方向 [SayDo](../../12-safety/saydo-benchmarking-the-safety-of-frontier-models-from-chat-to-closed-loop-robot-control/) 的「闭环放大模型缺陷」互为印证——闭环既是暴露问题的场景，也是需要用 verifier 补上的地方。
- **与 03 方向 Lento 1.0 的分层关系很清晰**：[Lento 1.0](../../03-embodied-llm/lento-10-unlocking-real-time-generalist-robot-use-agents-via-minimal-complete-interfaces/) 研究「模型与机器人之间的接口（ARI）」，本文研究「用户对话与任务执行之间的接口（task ID + MessageBus + 三类 skill 语义）」。两者都是 harness/系统工程路线，但一个向上接模型，一个向上接人。
- **读的时候要留个心眼**：这是 22 页的厂商技术报告，未经同行评审、未公开代码；WITA-Omni 为 AgiBot 内部模型，ServiceFlowBench 为作者自建且用 DeepSeek-V4.1-Flash 驱动用户模拟器，TARSphere-Bench 上绝对成功率也仍只有 31.67% / 36.11%。真机部分是案例研究而非统计实验，更多细节见「深度阅读」第 4 节。
- **本次按贡献指南先交 README.md + reading-notes.md**；translation.md 保留模板骨架，22 页篇幅较大，全文翻译建议后续按章节分批补充。

---

> 💡 **快速使用指南**
> - 想搞懂 $(用户, 话题, 任务)$ 绑定与层次任务图？看「深度阅读」第 2 节
> - 想核对六组基准的数字和消融？看上方关键数据表与第 3 节
> - 想知道它做不到什么、数据有哪些可比性陷阱？看第 4 节批判性思考
