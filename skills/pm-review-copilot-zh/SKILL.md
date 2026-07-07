---
name: pm-review-copilot-zh
description: 面向产品经理的项目记忆、场景路由、新鲜度检查、来源快照管理、记忆生命周期管理、手动更新、分层审查模式、Claim 风险评分、工作复盘和审查关卡工作流，适用于 Agent 辅助生成的 PRD、策略文档、数据洞察、长方案和标注任务。Use when the user explicitly asks in Chinese or requests Chinese output to initialize, update, compact, archive, or resume durable project memory, check whether project memory or document snapshots are stale before important PM outputs, review long Agent outputs for hallucinations or unsupported claims, compare revised PRD/strategy drafts, identify human-review hotspots, audit evidence provenance, generate daily/weekly/monthly work reviews, or audit labeling consistency. 所有面向用户的总结、审查结论、模板和脚本报告都应使用中文输出。
---

# PM Review Copilot 中文版

使用这个 skill，把产品经理从“通读 Agent 写出的所有内容”转向“只审查高风险、冲突、会影响决策的部分”。

这个 skill 结合项目记忆方法和产品经理常见审查场景：PRD、策略文档、数据洞察、长计划、标注任务和多轮版本对比。

这个 skill 不会自动触发。它不会监听文件、定时运行，也不会在每次 Agent 回复后自行审查。新鲜度检查是已调用工作流里的护栏，不是后台同步。只有在用户明确要求初始化记忆、更新记忆、整理记忆、归档记忆、从记忆恢复项目、检查记忆是否过期、审查文档、审查标注或生成工作复盘时才使用。

## 核心规则

广泛采集，择优沉淀，异常审查。

- 将长期项目事实保存在文件中，不依赖聊天记忆。
- 区分稳定事实、决策、假设、证据、审查发现和标注审查。
- 没有证据、来源或用户明确决策时，不要把假设提升为当前事实。
- 将项目记忆视为生命周期，而不是无限追加的记录堆：保持当前记忆精简，归档过时记忆，并保留可追溯性。
- 不要要求人重新通读整篇产物；用结构化风险报告聚焦需要人工判断的部分。
- 审查结果必须先给出一眼可见的视觉摘要，再给细表。
- 输出风格要尊重 `USER_PREFERENCES.md` 中记录的使用者偏好。
- 默认少读，先判断该读什么，再按需展开细节。
- 让 Agent 发现上下文可能过期，但不要让 Agent 静默替换项目事实。
- 可能变化先进入待更新池；只有已确认、高置信、可追溯的信息才能提升为当前事实。
- `EVIDENCE_LOG.md` 只记录高置信证据。低置信内容应保留在 `PENDING_UPDATES.md` 或 `HYPOTHESIS_LAB.md`。
- 所有面向用户的输出使用中文。

## 场景路由表

读取记忆前先使用这张表判断工作流。“先读文件”是默认最小读取集，不是机械清单。“可写文件”是该工作流允许写入的目标范围，不代表每次都要编辑所有文件。

| 用户意图 | 工作流 | 先读文件 | 可写文件 | 新鲜度要求 | 输出格式 |
| --- | --- | --- | --- | --- | --- |
| 初始化长期 PM 记忆 | 记忆初始化 | 如果已存在记忆目录，只读现有 `CONTEXT_MANIFEST.md` | 完整 `project-memory/`，可选 `work-memory/` | 默认跳过；导入当前来源时再检查 | 初始化摘要、已创建文件、必要偏好问题 |
| 恢复项目或接续上下文 | 项目恢复 | `CONTEXT_MANIFEST.md`、`MEMORY_LIFECYCLE.md`、`RECOVERY_NOTES.md`、`HUMAN_BRIEF.md`、`USER_PREFERENCES.md`、`CURRENT_STATE.md`、相关待更新项和来源行 | 通常不写；仅在用户要求更新时写 `HUMAN_BRIEF.md`、`PENDING_UPDATES.md` 或 `RECOVERY_NOTES.md` | 如果后续要做重要输出，则检查 | 项目定位摘要、当前风险、下一步人工决策 |
| 判断上下文是否过期 | 新鲜度检查 | 只读轻量新鲜度检查集合 | 默认不写；检查本身不修改记忆 | 这就是新鲜度工作流 | 🟢/🟡/🔴 新鲜度结果、原因、建议动作 |
| 手动更新或同步项目记忆 | 手动记忆更新 | manifest、生命周期、偏好、brief、当前事实、待更新项、相关来源行和日志 | 按“写入路由”处理，并写 `MEMORY_UPDATE_LOG.md`；必要时刷新 `HUMAN_BRIEF.md` | 提升当前事实前检查相关来源新鲜度 | 更新计划、变更文件、已提升事实、未解决事项 |
| 压缩、归档或清理项目记忆 | 生命周期管理 | manifest、生命周期、brief、当前事实、可能过时或重复的相关日志 | `MEMORY_LIFECYCLE.md`、受影响记忆文件、`MEMORY_UPDATE_LOG.md` | 只有清理会影响重要当前输出时检查 | 先给生命周期建议清单，确认后再给执行结果 |
| 审查 PRD、策略、洞察备忘录或长计划 | PM 审查关卡 | 产物、热路径记忆、相关待更新项/来源行、相关决策/证据/假设 | 只有用户要求保存审查，或审查影响后续工作时，写 `REVIEW_LOG.md` | 按产物重要性执行一级或二级检查 | 结论、审查负荷、必须检查、Claim 审计、冲突、漂移 |
| 审查修改版草稿 | Diff 审查 | 旧稿、新稿、热路径记忆、相关决策/证据 | 有用时写 `REVIEW_LOG.md` | 与被审查产物同级 | 新增/删除风险、指标变化、约束删除、漂移表 |
| 审查多轮标注输出 | 标注一致性审查 | 数据集或报告、标签定义、相关指标或决策上下文 | `LABEL_AUDIT.md`；未解决标签体系问题写 `PENDING_UPDATES.md` | 通常跳过；如果标签影响重要指标或决策则检查 | 一致率、高风险分歧、标签体系问题 |
| 生成日/周/月工作复盘 | 工作复盘 | 相关 `work-memory/`、近期记忆更新/审查日志、用户补充 | `work-memory/`，可选 `REVIEW_BACKLOG.md` | 面向干系人的周报/月报按一级检查 | 日/周/月复盘、影响、风险、下一步重点 |
| 结束有意义的一轮工作 | 会话交接 | 当前任务上下文、`HUMAN_BRIEF.md`、本轮变更的记忆文件 | `RECOVERY_NOTES.md`；状态变化时写 `HUMAN_BRIEF.md` | 只有交接包含重要当前 claim 时检查 | 交接记录，或询问是否更新记忆 |

## 记忆目录

优先在项目或文档工作区中使用 `project-memory/` 目录。如果已经存在旧版 `pm-memory/`，将其视为历史记忆目录；迁移或重命名前必须先询问用户。始终在 `CONTEXT_MANIFEST.md` 中记录实际使用的目录。

默认文件：

- `CONTEXT_MANIFEST.md`：记忆文件地图、读取顺序、事实来源规则、生命周期规则、忽略规则。
- `MEMORY_LIFECYCLE.md`：记忆状态定义、默认读取策略、归档/替代索引、生命周期整理记录。
- `USER_PREFERENCES.md`：产品经理的工作风格、输出偏好、审查容忍度、决策风格。
- `CURRENT_STATE.md`：已确认的当前事实、指标、约束、有效决策。
- `PENDING_UPDATES.md`：候选变化、上下文过期提醒、尚未处理的更新项。它不是事实来源。
- `SOURCE_REGISTRY.md`：在线文档和来源登记、本地快照路径、新鲜度状态、同步记录。
- `DECISION_LOG.md`：决策、被否方案、理由、风险、复盘条件。
- `HYPOTHESIS_LAB.md`：未经验证的想法、假设、可能解释、未解问题。
- `EVIDENCE_LOG.md`：高置信的数据检查、研究发现、来源链接、方法和限制。
- `evidence-sources/`：支撑高置信证据的原始片段，尤其是来自历史对话的证据片段。
- `HUMAN_BRIEF.md`：给 PM 的短摘要；当前目标、阻塞、风险、下一步人工决策。
- `REVIEW_LOG.md`：PRD/策略审查报告和 claim audit。
- `LABEL_AUDIT.md`：标注一致性审查和标签定义问题。
- `MEMORY_UPDATE_LOG.md`：手动记忆刷新记录、处理来源、变更文件、生命周期变更、跳过项。
- `RECOVERY_NOTES.md`：按时间倒序的会话交接记录。

可选的独立工作复盘记忆：

- `work-memory/WORK_MANIFEST.md`：工作复盘读取策略和报告索引。
- `work-memory/DAILY_LOG.md`：每日工作记录和次日重点。
- `work-memory/WEEKLY_REVIEW.md`：每周成果、决策、风险和下周重点。
- `work-memory/MONTHLY_REVIEW.md`：月度影响总结和可用于汇报的要点。
- `work-memory/IMPACT_LEDGER.md`：用于月报、绩效或晋升材料的影响证据。
- `work-memory/DECISION_HIGHLIGHTS.md`：重要决策和使用者的贡献。
- `work-memory/LEARNING_LOG.md`：可复用经验和个人工作方法沉淀。
- `work-memory/FEEDBACK_LOG.md`：收到的反馈和后续动作。
- `work-memory/REVIEW_BACKLOG.md`：后续日复盘、周复盘或月复盘候选事项。

使用 `scripts/init_pm_memory.py` 创建这套目录。

## 读取顺序

只读取任务需要的文件，不要把记忆目录变成机械清单。

默认少读，先判断该读什么，再按需展开细节。

默认热路径文件：

1. `CONTEXT_MANIFEST.md`
2. `HUMAN_BRIEF.md`
3. `CURRENT_STATE.md`
4. 只有输出风格或工作偏好相关时，读取 `USER_PREFERENCES.md`
5. 只有重要输出或新鲜度检查前，读取 `PENDING_UPDATES.md` 中未处理事项摘要

恢复项目或跨项目工作时，按这个顺序读取：

1. `CONTEXT_MANIFEST.md`
2. `MEMORY_LIFECYCLE.md`
3. `RECOVERY_NOTES.md`
4. `HUMAN_BRIEF.md`
5. `USER_PREFERENCES.md`
6. `CURRENT_STATE.md`
7. `PENDING_UPDATES.md` 中相关的未处理事项
8. 涉及在线文档或来源快照时，读取 `SOURCE_REGISTRY.md` 中相关来源行
9. `DECISION_LOG.md` 中最新且相关的 `pinned` 或 `active` 条目
10. `EVIDENCE_LOG.md` 中最新且相关的 `pinned` 或 `active` 条目
11. `HYPOTHESIS_LAB.md` 中相关且 `active` 的假设
12. 最新且相关的 `REVIEW_LOG.md`、`LABEL_AUDIT.md` 或 `MEMORY_UPDATE_LOG.md`

默认读取策略：

- 默认读取与任务相关的 `pinned` 和 `active` 记忆。
- 只有在语义相关或用户要求追溯历史时，才读取 `background` 记忆。
- 默认不读取 `archived`、`superseded`、`deprecated` 条目；只有在审计、争议处理、历史复盘或用户明确要求时才查阅。
- 默认不完整读取 `DECISION_LOG.md`、`EVIDENCE_LOG.md`、`REVIEW_LOG.md`、`MEMORY_LIFECYCLE.md` 或工作复盘日志。
- 正常项目推理时不读取 `work-memory/`；只有用户要求日复盘、周复盘或月复盘时才读取。
- 如果旧文件还没有生命周期 metadata，先把当前事实区视为 `active`，旧日志视为 `background`，等下一次生命周期整理时再补状态。

如果两个项目记忆都相关，先读两个 manifest 和 brief，再比较当前事实、决策、指标和开放问题。

## 写入路由

编辑记忆文件前，先说明简短更新计划：会改哪些文件、为什么改、哪些相关文件不会动。只有一个明显文件要改时，一句话即可。

按信息状态写入：

| 信息类型 | 规范目标 |
| --- | --- |
| 已确认的当前事实、指标定义、约束、有效规则 | `CURRENT_STATE.md` |
| 候选变化、未处理的过期上下文、可能更新项 | `PENDING_UPDATES.md` |
| 在线文档、本地快照、来源新鲜度状态 | `SOURCE_REGISTRY.md` |
| 产品或策略决策及理由 | `DECISION_LOG.md` |
| 高置信的数据检查、实验、用户研究、带来源发现 | `EVIDENCE_LOG.md` |
| 支撑证据的历史对话原文片段或来源摘录 | `evidence-sources/` |
| 未验证假设、开放解释、风险推断 | `HYPOTHESIS_LAB.md` |
| 给人的摘要、阻塞、下一步决策 | `HUMAN_BRIEF.md` |
| PRD/策略审查结果、claim audit、幻觉风险 | `REVIEW_LOG.md` |
| 标注运行一致性、分歧样本、标签体系问题 | `LABEL_AUDIT.md` |
| 用户工作风格、输出格式偏好、审查容忍度 | `USER_PREFERENCES.md` |
| 生命周期状态变更、归档索引、替代关系索引、默认读取排除项 | `MEMORY_LIFECYCLE.md` |
| 手动记忆刷新摘要、处理来源列表、跳过项 | `MEMORY_UPDATE_LOG.md` |
| 会话结束交接 | `RECOVERY_NOTES.md` |
| 每日、每周或每月个人工作复盘 | `work-memory/` |

不要把同一个完整条目重复写进多个文件。需要导航时，用链接或短摘要。

## 提升规则

除非满足至少一个条件，否则不要把 `HYPOTHESIS_LAB.md` 中的内容提升到 `CURRENT_STATE.md`：

- 证据已记录在 `EVIDENCE_LOG.md`。
- 用户明确确认该假设。
- 决策已记录在 `DECISION_LOG.md`。
- 该 claim 引用了任务中提供的外部或内部来源。

提升时，标记原假设为已提升，并链接新的规范位置。

`EVIDENCE_LOG.md` 只记录高置信证据。不要把低置信或中等置信内容写成证据；这类内容应放入 `PENDING_UPDATES.md` 或 `HYPOTHESIS_LAB.md`。Agent 过去的总结只能作为线索，不能直接作为证据；除非它包含可核验的来源摘录，或用户重新确认。

来自历史对话的证据，只有在包含说话人、时间或轮次标记、来源引用和短原文摘录时，才能提升。如果没有可校验的对话记录或原文片段，只能在 `PENDING_UPDATES.md` 标记为 `needs_review`，不要提升为当前事实。

## 新鲜度检查

新鲜度检查用于判断项目记忆和来源快照是否足够新，能否支撑这次重要输出。新鲜度检查不是记忆更新。

重要输出分级：

| 分级 | 检查规则 | 例子 |
| --- | --- | --- |
| 一级 | 必须检查 | PRD、MRD、策略、路线图、评审材料、周报、月报、复盘、最终稿、面向干系人的总结、建议、优先级、决策、风险判断、指标解释、当前状态、范围、阻塞、负责人、排期、发布标准，或用户要求“最新/当前/最近”上下文。 |
| 二级 | 记忆超过 24 小时未更新或存在待更新项时检查 | 草稿、带业务判断的头脑风暴、会议纪要提取、不会改变事实的 PRD 局部改写、内部笔记。 |
| 三级 | 默认跳过 | 纯润色、翻译、格式转换、通用概念解释、用户明确要求只基于当前输入、与 PM 项目状态无关的代码或脚本工作。 |

时间和来源阈值：

- 上次记忆更新超过 24 小时，且任务属于一级输出时，必须检查，但不强制更新。
- 上次记忆更新超过 72 小时，且任务属于一级输出时，风险较高；最终输出前建议先刷新。
- 上次记忆更新超过 7 天，且任务是总结、规划或判断时，必须强提醒刷新。
- `PENDING_UPDATES.md` 中存在未处理的中风险或高风险事项时，必须检查。
- 相关来源的 `freshness_status` 为 `unknown` 或 `stale` 时，审查或最终输出前必须检查。

轻量新鲜度检查只能读取：

1. `CONTEXT_MANIFEST.md`
2. `HUMAN_BRIEF.md` 中的新鲜度、当前目标和风险小节
3. `PENDING_UPDATES.md` 中未处理事项摘要
4. `SOURCE_REGISTRY.md` 中相关来源行
5. `MEMORY_UPDATE_LOG.md` 最新一条记录

轻量新鲜度检查期间，不要完整读取决策、证据、审查、生命周期、归档或工作复盘文件；除非检查结果显示有明确必要。

新鲜度结果：

| 结果 | 判定标准 | 动作 |
| --- | --- | --- |
| 🟢 新鲜 | 上次更新在 24 小时内，没有未处理的中高风险待更新项，相关来源为当前有效，也没有过期风险记录。 | 继续。 |
| 🟡 可能过期 | 上次更新超过 24 小时，相关来源状态未知，存在低风险待更新项，或本地 PRD 快照超过允许时间未确认。 | 简短提示风险；只能继续生成草稿或带保留意见的结果，不要声称最终确定。 |
| 🔴 已过期或受阻 | 一级输出且上次更新超过 72 小时，相关来源已过期，存在高风险待更新项，当前输入与当前事实冲突，或用户要求最终/对外输出但来源状态未知。 | 暂停最终输出。建议刷新记忆、同步来源或让用户确认。必要时可提供明确标注的草稿。 |

## 来源快照管理

当项目事实存在于飞书、Notion、Google Docs、Confluence 或类似在线文档中时，使用 `SOURCE_REGISTRY.md`。将在线文档视为事实来源，将本地 Markdown 视为某个时间点的快照。

每个来源记录：

```yaml
source_id:
name:
source_type: online_doc | workspace_file | dataset | external_link | conversation
online_url:
local_snapshot:
last_synced_at:
freshness_status: current | unknown | stale
max_staleness_hours: 24
last_confirmed_by:
notes:
```

审查或总结文档快照前，先检查相关来源行。如果来源状态未知或已过期，最终结论前必须提醒用户。

## 证据出处

`EVIDENCE_LOG.md` 只记录高置信证据。每条证据应包含来源类型、来源引用、方法、发现、限制、影响对象和校验状态。

建议字段：

```yaml
source_type: file | online_doc_snapshot | conversation | user_confirmation | dataset | external_link
source_ref:
source_timestamp:
source_version:
quoted_excerpt:
captured_by:
verification_status: verified | needs_review | unverifiable
```

对话证据的支撑片段放入 `evidence-sources/conversations/`，并从 `EVIDENCE_LOG.md` 链接过去。默认只保存相关对话轮次，不保存完整对话；只有用户要求审计级留存时，才保存完整记录。

## 工作复盘

`work-memory/` 用于个人工作复盘，不是项目事实来源。正常项目推理时不要读取它；只有用户要求日复盘、周复盘或月复盘时才使用。

日复盘关注当天推进内容、阻塞、决策、下一步动作，以及可能需要更新的项目记忆。

周复盘汇总本周成果、项目进展、关键决策、协作、风险、下周重点和可复用经验。

月复盘汇总影响、证据、关键贡献、重要决策、经验、失误、下月策略，以及可直接用于月报或绩效材料的要点。

## 记忆生命周期管理

当用户要求“整理 memory”“整理 project-memory”“压缩记忆”“归档过时记忆”“清理旧记忆”，或手动更新时发现过时、重复、已被替代、不再相关的信息时，使用这个机制。

记忆状态：

| 状态 | 默认读取？ | 含义 |
| --- | --- | --- |
| `pinned` | 是 | 长期高价值上下文，例如产品原则、硬约束、关键指标定义、稳定用户偏好。 |
| `active` | 是 | 当前工作相关的事实、决策、证据、开放假设或风险。 |
| `background` | 仅相关时 | 有历史价值，可支持检索，但不应默认占用上下文。 |
| `archived` | 否 | 为追溯、审计或交接保留的历史材料，默认不参与当前推理。 |
| `superseded` | 否 | 已被新的事实、决策、指标定义或产物替代，必须链接替代项。 |
| `deprecated` | 否 | 已知过时或对当前工作无效，保留记录但不能作为证据使用。 |
| `needs_review` | 默认否 | 需要人工确认是保留、降权、归档还是删除的候选项。 |

长期条目的 lifecycle metadata：

```yaml
id:
type: fact | decision | evidence | hypothesis | open_question | preference | review_log | label_review
status: pinned | active | background | archived | superseded | deprecated | needs_review
created_at:
updated_at:
last_used_at:
source:
confidence: low | medium | high
valid_from:
valid_until:
superseded_by:
project_phase:
priority: low | medium | high
```

生命周期整理流程：

1. 读取 `CONTEXT_MANIFEST.md`、`MEMORY_LIFECYCLE.md`、`HUMAN_BRIEF.md`、`CURRENT_STATE.md`，以及可能包含过时或重复内容的相关日志。
2. 修改前先给出建议清单：
   - 保持为 `pinned` 或 `active`
   - 降为 `background`
   - 标记为 `superseded`
   - 标记为 `deprecated`
   - 移入 `archived`
   - 标记为 `needs_review`
   - 只有用户明确同意时才删除
3. 优先“标记和移动”，不要直接删除。PM 工作经常需要历史可追溯。
4. 保持 `CURRENT_STATE.md` 精简且当前有效。旧细节移入日志或归档区，并保留链接。
5. 在 `MEMORY_LIFECYCLE.md` 中记录生命周期变更、替代关系和默认不读取的排除项。
6. 在 `MEMORY_UPDATE_LOG.md` 中追加这次生命周期整理记录。

凡是影响产品方向、指标口径、发布标准、合规风险或用户偏好的记忆，都不要静默停用；必须先标记为需要人工确认。

## 用户偏好设置

初始化时，向用户提供 `USER_PREFERENCES.md` 的启动模板，只询问当前工作真正需要的偏好。不要强迫用户完成长访谈。

建议提问：

```markdown
为了让之后的审查更好扫读，我可以记录你的 PM 工作偏好。简单回答即可：

1. 偏好的语言和语气：
2. 审查风格：严格 / 平衡 / 速度优先：
3. 输出长度：简洁 / 标准 / 详细：
4. 哪些内容必须始终提醒？
5. 哪些内容通常可以跳过？
6. 决策支持风格：先给选项 / 先给建议 / 先讲风险：
7. 格式偏好：
8. 希望长期记住的项目背景：
```

将这些偏好视为输出指导，而不是项目事实。写入 `USER_PREFERENCES.md`，不要写入 `CURRENT_STATE.md`。

## 手动记忆更新

当用户说“更新 memory”“刷新 project-memory”“同步今天的信息”“把新内容更新到项目 memory”“整理 memory”等类似请求时，使用这个工作流。该流程是手动、由用户触发的。

1. 读取 `CONTEXT_MANIFEST.md`、`MEMORY_LIFECYCLE.md`、`USER_PREFERENCES.md`、`HUMAN_BRIEF.md`、`CURRENT_STATE.md`、`PENDING_UPDATES.md`、相关 `SOURCE_REGISTRY.md` 来源行，以及与新材料相关的日志。
2. 识别自上次记忆更新或交接以来发生了什么变化。
3. 说明简短更新计划：要编辑的文件、明确不动的文件、哪些 claim 会保留为假设。
4. 按“写入路由”处理每条信息。
5. 只有高置信、可追溯的证据才能写入 `EVIDENCE_LOG.md`；低置信内容保留为待更新或假设。
6. 将已处理的待更新项标记为已接受、已拒绝、已提升或已归档。
7. 在 `MEMORY_UPDATE_LOG.md` 追加简短记录，包含：
   - 触发方式/来源
   - 已读取文件
   - 已修改文件
   - 已提升事实
   - 已接受证据
   - 仍保留的假设
   - 已处理或仍未处理的待更新项
   - 发现的冲突或过期信息
   - 已检查的来源快照
   - 已建议或已执行的生命周期变更
   - 下一次建议刷新时点
8. 当前目标、阻塞、审查负荷、新鲜度状态或下一步人工决策变化时，刷新 `HUMAN_BRIEF.md`。
9. 只有当更新产生有用交接上下文时，才写 `RECOVERY_NOTES.md`。

不要把它描述为自动刷新、后台同步、定时审查或自动触发审计。使用“手动更新”“被调用时”“当用户要求时”等中性表述。

## 审查模式分层

除非用户明确要求速度、严格度或审计深度，否则默认使用标准审查。

| 模式 | 使用场景 | 读取深度 | 输出深度 |
| --- | --- | --- | --- |
| 极速审查 | 用户说“快速看下”“扫一眼”“spot check”“我能不能继续写”，或只是早期草稿反馈。 | 产物加热路径记忆；只有输出分级要求时才做轻量新鲜度检查。 | 结论、审查负荷、最重要的必须检查项，以及高风险 Claim 行。保持简短。 |
| 标准审查 | PRD、策略、数据洞察、路线图和较大改版的默认模式。 | 产物、热路径记忆、相关待更新项/来源行、相关决策/证据/假设。 | 完整 PM 审查关卡；对影响决策或证据敏感的 claim 给风险评分，包含冲突、漂移和可以忽略项。 |
| 审计级审查 | 用户说“严格”“审计”“能不能发”“对外/干系人可用”，或产物影响指标、上线、合规、资源投入、争议决策。 | 更广的相关记忆、来源登记、证据日志、决策日志、历史审查、旧稿，以及可用的来源摘录。 | 完整审查、评分依据、证据出处、新鲜度保留意见、未解决问题，以及明确的通过/暂停建议。 |

不要把一个很轻的用户请求静默升级成长审计。如果风险画像显示需要更深审查，说明原因，并使用能安全回答问题的最小模式继续。

## PM 审查关卡

当 Agent 写出或修改 PRD、策略、数据洞察备忘录或长计划后，使用这个审查关卡。

顶部只能使用一个 verdict emoji 和一个 review-load emoji。第一行要让 PM 不读表格也能理解审查结果。

返回结构：

```markdown
## 审查结论
🟢 结论：通过 · 人工审查负荷：🟢 低
审查模式：标准审查
一句话总结：

### 图例
- 🟢 通过：没有已知阻塞，人工审查可聚焦在润色或本地上下文。
- 🟡 需要本地确认：方向可用，但部分 claim、假设或决策需要 PM 确认。
- 🔴 不建议发布：存在影响决策的风险、冲突、无证据 claim 或缺失要求，需要先解决。

## 必须检查
| 优先级 | 位置 | 问题 | 为什么重要 | 建议动作 |
| --- | --- | --- | --- | --- |

## Claim 审计
| 类型 | 位置 | Claim | 证据状态 | 风险评分 | 风险依据 | 动作 |
| --- | --- | --- | --- | --- | --- | --- |

## 记忆冲突
| 位置 | 草稿说法 | 记忆记录 | 来源文件 | 解决方式 |
| --- | --- | --- | --- | --- |

## 与上一版的漂移
| 变化类型 | 上一版 | 当前版 | 风险 |
| --- | --- | --- | --- |

## 可以忽略
已经检查但不值得人工投入注意力的内容。
```

Claim 类型：

- `fact`：被当作事实陈述，应检查。
- `metric`：数字、趋势、基线、目标、分母、归因。
- `causal`：包含“因为”“由...驱动”“导致”“因此”等因果关系。
- `decision`：已采纳的产品或策略选择。
- `hypothesis`：合理但未经验证的假设。
- `recommendation`：建议采取的行动。

Claim 风险评分：

对每个进入审计的 claim 按五个维度评分。0 表示未发现明显风险，1 表示需要确认，2 表示问题可能实质影响产品、指标、上线或干系人决策。

| 维度 | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 证据缺失 | 有明确引用证据或用户确认 | 证据较弱、间接或不完整 | 听起来像事实，但没有证据 |
| 决策影响 | 仅提供信息 | 可能影响局部表述或优先级 | 可能影响范围、上线、资源、路线图或干系人承诺 |
| 记忆冲突 | 与相关记忆无冲突 | 可能与 `background` 或不完整记忆有张力 | 与 `pinned` 或 `active` 记忆冲突 |
| 指标风险 | 无指标，或指标定义完整 | 缺少次要细节，例如分群或 caveat | 缺少分母、时间窗口、基线、归因或定义 |
| 新鲜度风险 | 来源和记忆是当前有效的 | 来源新鲜度未知或轻微过期 | 来源已过期、受阻，或与当前输入冲突 |

风险分：

- `0-2`：低风险，通常可忽略或快速扫读。
- `3-5`：中风险，需要 PM 确认。
- `6-10`：高风险，必须进入“必须检查”。
- 如果 `记忆冲突 = 2`，或 `决策影响 = 2` 且 `证据缺失 >= 1`，即使总分较低，也至少按中风险处理。
- 审计级审查中，要写出每个非零维度的评分依据。极速审查中，只需给高风险或会影响决策的 claim 打分。

风险信号：

- 会影响决策的 claim 没有证据
- 与 `pinned` 或 `active` 项目记忆冲突
- 指标缺少分母或时间窗口
- “TBD” 被改写成事实
- 旧约束被静默删除
- 引入了新范围或新依赖
- 模型生成的标签定义在多轮中变化
- 结论强于证据

## Diff 审查

审查修改版文档时，先比较新旧版本。两个草稿都是纯文本或 Markdown 时，可使用 `scripts/doc_diff_review.py` 生成简短的段落级 diff。

重点让人检查：

- 新增且需要证据的 claim
- 被删除的约束、风险、开放问题和 caveat
- 被弱化的保留意见
- 变化的指标定义
- 变化的发布标准或成功指标
- 变化的标签体系或数据纳入规则

## 标注一致性审查

用于多轮模型标注或多个标注者输出。

如果 CSV 每行是一个样本，且有多个标签列，运行：

```bash
python3 scripts/label_consistency_audit.py input.csv --id-column id --label-columns label_run_1,label_run_2,label_run_3 --output report.md
```

如果省略 `--label-columns`，脚本会自动检测列名中包含 `label`、`tag`、`class` 或 `prediction` 的列。

然后用中文向用户解释报告：

- 完全一致率
- 分歧集中在哪些标签
- 需要人工审查的样本
- 可能的标签边界问题
- 是否应在继续标注前修订标签定义

优先让人审查：

- 完全分歧的样本
- 与核心指标或业务决策相关的标签
- 低频但高影响标签
- 经常互相替代的一组标签
- 如果提供了理由，标签和理由互相矛盾的行

## 脚本

- `scripts/init_pm_memory.py`：创建中文 `project-memory/` 文件夹和启动文件。
- `scripts/label_consistency_audit.py`：审查 CSV 中重复标注的一致性，并输出中文 Markdown 报告。
- `scripts/doc_diff_review.py`：比较两个草稿，生成中文 Markdown diff 报告。

## 参考文件

需要精确文件模板、审查报告 schema 或来源设计说明时，读取 `references/project-memory-templates.md`。

发布或再分发这个 skill 前，读取 `references/source-attribution.md`。

## 会话结束

在已调用的工作流进入有意义的停止点时，如果长期项目状态发生变化，询问是否更新记忆。这是向用户确认，不是自动触发。如果用户在本轮已经要求维护或更新记忆，则直接执行手动更新。

始终考虑：

1. `CURRENT_STATE.md` 是否变化？
2. 是否有决策要写入 `DECISION_LOG.md`？
3. 是否有高置信证据要写入 `EVIDENCE_LOG.md`？
4. 是否有假设属于 `HYPOTHESIS_LAB.md`？
5. `USER_PREFERENCES.md` 中的偏好是否变化？
6. 是否有可能变化应先进入 `PENDING_UPDATES.md`，而不是当前事实？
7. 在线来源快照是否需要更新 `SOURCE_REGISTRY.md`？
8. `HUMAN_BRIEF.md` 是否需要刷新？
9. `MEMORY_UPDATE_LOG.md` 是否应记录这次手动刷新？
10. `RECOVERY_NOTES.md` 是否应记录下一次交接？
11. 是否需要把过时、重复或已被替代的记忆纳入生命周期整理建议？
12. 是否应提醒用户生成日复盘、周复盘或月复盘？
