#!/usr/bin/env python3
"""创建中文 PM 审查 project-memory 工作区。"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


TEMPLATES: dict[str, str] = {
    "CONTEXT_MANIFEST.md": """# 上下文清单

## 项目
- 名称：{project_name}
- 负责人：
- 记忆目录：`{memory_root}/`
- 文档语言：中文

## 读取顺序
默认热路径：`CONTEXT_MANIFEST.md`、`HUMAN_BRIEF.md`、`CURRENT_STATE.md`。

恢复项目或跨项目工作时：
1. `MEMORY_LIFECYCLE.md`
2. `RECOVERY_NOTES.md`
3. `HUMAN_BRIEF.md`
4. 输出风格相关时读取 `USER_PREFERENCES.md`
5. `CURRENT_STATE.md`
6. `PENDING_UPDATES.md` 中相关的未处理事项
7. `SOURCE_REGISTRY.md` 中相关来源行
8. 相关的 `DECISION_LOG.md`
9. 相关的高置信 `EVIDENCE_LOG.md`
10. 相关的 `HYPOTHESIS_LAB.md`
11. 相关的 `REVIEW_LOG.md`、`LABEL_AUDIT.md` 或 `MEMORY_UPDATE_LOG.md`

## 规范职责
- 用户风格和审查偏好：`USER_PREFERENCES.md`
- 记忆生命周期策略和归档索引：`MEMORY_LIFECYCLE.md`
- 当前事实：`CURRENT_STATE.md`
- 候选变化、未处理的过期上下文：`PENDING_UPDATES.md`
- 在线来源登记和快照新鲜度：`SOURCE_REGISTRY.md`
- 决策和理由：`DECISION_LOG.md`
- 证据和来源检查：`EVIDENCE_LOG.md`
- 证据原文片段：`evidence-sources/`
- 未验证想法：`HYPOTHESIS_LAB.md`
- 人类审查界面：`HUMAN_BRIEF.md`
- PRD/策略审查历史：`REVIEW_LOG.md`
- 标注审计历史：`LABEL_AUDIT.md`
- 手动记忆刷新历史：`MEMORY_UPDATE_LOG.md`
- 恢复交接：`RECOVERY_NOTES.md`

## 冲突处理规则
当前事实冲突时，按以下优先级处理：
1. `CURRENT_STATE.md`
2. 最新且相关的 `DECISION_LOG.md`
3. 最新且相关的 `EVIDENCE_LOG.md`
4. 最新的 `RECOVERY_NOTES.md`
5. `HUMAN_BRIEF.md`
6. `HYPOTHESIS_LAB.md`

合并冲突前先报告。

## 生命周期规则
- 默认读取状态：`pinned`、`active`。
- 只有相关时才读取 `background`。
- 默认不读取 `archived`、`superseded`、`deprecated`。
- 正常项目推理时不读取工作复盘文件，除非用户明确要求。
- 未经用户明确同意，不删除长期记忆。

## 新鲜度规则
- 一级重要输出必须进行新鲜度检查。
- 上次记忆更新超过 24 小时，且任务属于一级输出时，必须检查。
- 上次记忆更新超过 72 小时，且任务属于一级输出时，应暂停最终输出，直到记忆或来源被刷新或确认。
- 来源快照未知或已过期时，最终审查结论前必须说明。

## 忽略
- `.git/`
- `node_modules/`
- `dist/`
- `build/`
- `.cache/`
- `tmp/`
- 生成导出物，除非用户明确要求
""",
    "MEMORY_LIFECYCLE.md": """# 记忆生命周期

这个文件用于让项目记忆长期保持可用。记忆不是无限追加的记录堆：随着项目变化，旧记忆应该被提升、降权、归档或标记为已被替代。

## 状态定义
| 状态 | 默认读取？ | 含义 |
| --- | --- | --- |
| `pinned` | 是 | 长期高价值上下文，应始终优先考虑。 |
| `active` | 是 | 当前工作相关的事实、决策、证据、假设或风险。 |
| `background` | 仅相关时 | 有历史价值，但不应默认占用上下文。 |
| `archived` | 否 | 为追溯或审计保留的历史材料。 |
| `superseded` | 否 | 已被新的事实、决策、指标定义或产物替代。 |
| `deprecated` | 否 | 已知过时或对当前工作无效。 |
| `needs_review` | 默认否 | 需要人工确认是保留、归档还是删除。 |

## 默认读取策略
- 读取与任务相关的 `pinned` 和 `active` 记忆。
- 只有语义相关或用户要求追溯历史时，才读取 `background` 记忆。
- 默认跳过 `archived`、`superseded`、`deprecated`。

## 替代关系索引
| 旧条目 | 状态 | 替代项 | 原因 | 日期 |
| --- | --- | --- | --- | --- |

## 归档索引
| 条目 | 来源文件 | 归档原因 | 日期 | 检索说明 |
| --- | --- | --- | --- | --- |

## 生命周期整理记录
### YYYY-MM-DD - 整理标题
- 触发方式/来源：
- 保持 active：
- 降为 background：
- 标记 superseded：
- 标记 deprecated：
- 已归档：
- 需要人工确认：
""",
    "USER_PREFERENCES.md": """# 用户偏好

这个文件用于记录 PM 的工作偏好。不要把偏好当作项目事实。

## 快速设置问题
只回答当前重要的部分即可。

1. 偏好的语言和语气：
2. 审查风格：严格 | 平衡 | 速度优先
3. 输出长度：简洁 | 标准 | 详细
4. 哪些内容必须始终提醒？
5. 哪些内容通常可以跳过？
6. 决策支持风格：先给选项 | 先给建议 | 先讲风险
7. 格式偏好：
8. 希望长期记住的项目背景：

## 当前偏好
- 语言：
- 语气：
- 审查严格度：
- 偏好的摘要形态：
- 表格：是 | 否 | 仅审计时使用
- 视觉结论：是 | 否
- 人工审查容忍度：
- 始终提醒：
- 通常跳过：
- 决策支持风格：

## 使用中学到的偏好
| 日期 | 学到的偏好 | 来源 |
| --- | --- | --- |
""",
    "CURRENT_STATE.md": """# 当前状态

## 稳定事实
- 

## 指标和定义
| 指标 | 定义 | 来源 | 最后确认时间 | 备注 |
| --- | --- | --- | --- | --- |

## 当前有效决策
- 

## 当前上下文
- 当前目标：
- 当前阶段：
- 主要阻塞：
- 下一步人工决策：

## 约束
- 

## 已废弃或退休
| 项目 | 替代项 | 原因 | 日期 |
| --- | --- | --- | --- |
""",
    "PENDING_UPDATES.md": """# 待更新项

这个文件用于记录可能需要刷新记忆的变化。它是候选池，不是项目事实。

## 未处理
### PU-YYYYMMDD-001 - 标题
```yaml
created_at:
source:
topic:
risk_level: low | medium | high
affects: fact | decision | metric | scope | timeline | owner | blocker | preference | evidence | hypothesis
status: unresolved | accepted | rejected | promoted | archived
suggested_target:
```
- 摘要：
- 为什么可能重要：
- 需要确认：

## 已处理
| ID | 处理结果 | 目标位置或原因 | 日期 |
| --- | --- | --- | --- |
""",
    "SOURCE_REGISTRY.md": """# 来源登记

这个文件用于记录在线来源、本地快照和新鲜度状态。在线文档是事实来源，本地 Markdown 是快照。

## 来源列表
| 来源 ID | 名称 | 类型 | 在线地址 | 本地快照 | 最近同步 | 新鲜度 | 最大时效 | 最近确认人 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 来源记录模板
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
""",
    "DECISION_LOG.md": """# 决策日志

## YYYY-MM-DD - 决策标题
- 状态：已采纳 | 已拒绝 | 延后 | 已被替代
- 背景：
- 考虑过的选项：
- 决策：
- 理由：
- 风险：
- 复盘条件：
- 证据链接：
""",
    "EVIDENCE_LOG.md": """# 证据日志

只记录高置信证据。不要在这里保存低置信或中等置信证据。

## YYYY-MM-DD - 证据标题
- 来源类型：file | online_doc_snapshot | conversation | user_confirmation | dataset | external_link
- 来源引用：
- 来源时间：
- 来源版本：
- 原文摘录：
- 方法：
- 发现：
- 置信度：高
- 校验状态：verified | needs_review | unverifiable
- 限制：
- 影响：
- 相关假设：
""",
    "evidence-sources/conversations/README.md": """# 历史对话证据来源

只保存能支撑高置信证据的相关对话轮次。除非用户要求审计级留存，否则不要保存完整对话。

## YYYY-MM-DD - 对话标题
- 项目：
- 来源：Codex 对话 | 粘贴的对话记录 | 会议纪要 | 其他
- 记录者：
- 记录原因：
- 相关证据条目：

### 轮次 ID
- 说话人：
- 时间：
- 主题：
- 原文：
>

- 提取出的证据：
- 建议写入位置：
- 置信度：高
""",
    "HYPOTHESIS_LAB.md": """# 假设实验室

## 原始想法
- [ ] 假设：
  - 为什么重要：
  - 如何验证：

## 工作假设
### HYP-001 - 标题
- 状态：开放 | 验证中 | 已提升 | 已放弃
- Claim：
- 所需证据：
- 反对意见：
- 复盘条件：
""",
    "HUMAN_BRIEF.md": """# 人类简报

## 记忆新鲜度
- 上次记忆更新：
- 未处理待更新项：0
- 相关来源快照风险：无 | 未知 | 已过期
- 最终输出前建议动作：

## 注意力摘要
- 当前目标：
- 最大风险：
- 下一步决策：
- 审查负荷：低 | 中 | 高

## 跟踪事项
| 事项 | 状态 | 下一步动作或阻塞 | 来源 |
| --- | --- | --- | --- |

## 必须检查
- 

## 最近变化
- 
""",
    "REVIEW_LOG.md": """# 审查日志

## YYYY-MM-DD - 产物标题
- 产物：
- 结论：🟢 通过 | 🟡 需要本地确认 | 🔴 不建议发布
- 人工审查负荷：🟢 低 | 🟡 中 | 🔴 高
- 一句话总结：

### 必须检查
| 优先级 | 位置 | 问题 | 为什么重要 | 建议动作 |
| --- | --- | --- | --- | --- |

### Claim 审计
| 类型 | 位置 | Claim | 证据状态 | 风险评分 | 风险依据 | 动作 |
| --- | --- | --- | --- | --- | --- | --- |

### 记忆冲突
| 位置 | 草稿说法 | 记忆记录 | 来源文件 | 解决方式 |
| --- | --- | --- | --- | --- |

### 与上一版的漂移
| 变化类型 | 上一版 | 当前版 | 风险 |
| --- | --- | --- | --- |
""",
    "LABEL_AUDIT.md": """# 标注审计

## YYYY-MM-DD - 数据集或标签体系
- 数据集：
- 标签定义版本：
- 对比轮次：
- 完全一致率：
- 人工审查数量：

### 高风险分歧
| 样本 ID | 标签 | 风险原因 | 建议人工动作 |
| --- | --- | --- | --- |

### 标签体系问题
| 标签对 | 症状 | 建议定义调整 |
| --- | --- | --- |
""",
    "MEMORY_UPDATE_LOG.md": """# 记忆更新日志

仅用于记录手动、由用户触发的记忆刷新。

## YYYY-MM-DD HH:MM - 手动更新
- 触发方式/来源：
- 已读取文件：
- 已修改文件：
- 已提升事实：
- 已接受证据：
- 仍保留的假设：
- 已处理或仍未处理的待更新项：
- 发现的冲突或过期信息：
- 已检查的来源快照：
- 已建议或已执行的生命周期变更：
- 因不具备长期价值而跳过：
- 下一次建议刷新时点：
""",
    "RECOVERY_NOTES.md": """# 恢复记录

## {timestamp}
- 发生了什么变化：PM 记忆工作区已初始化。
- 当前确定为真：
- 当前阻塞：
- 下一步动作：
- 下次优先读取文件：`CONTEXT_MANIFEST.md`、`HUMAN_BRIEF.md`、`CURRENT_STATE.md`
""",
    ".contextignore": """.git/
node_modules/
dist/
build/
.cache/
tmp/
*.log
generated/
exports/
""",
}


WORK_TEMPLATES: dict[str, str] = {
    "WORK_MANIFEST.md": """# 工作复盘清单

`work-memory/` 用于个人工作复盘，不是项目事实。正常项目推理时不要读取这个目录；只有用户要求日复盘、周复盘或月复盘时才读取。

## 报告文件
- 日志：`DAILY_LOG.md`
- 周复盘：`WEEKLY_REVIEW.md`
- 月复盘：`MONTHLY_REVIEW.md`
- 影响记录：`IMPACT_LEDGER.md`
- 决策亮点：`DECISION_HIGHLIGHTS.md`
- 经验日志：`LEARNING_LOG.md`
- 反馈日志：`FEEDBACK_LOG.md`
- 复盘候选池：`REVIEW_BACKLOG.md`
""",
    "DAILY_LOG.md": """# 每日记录

## YYYY-MM-DD
- 主要推进：
- 关键决策或取舍：
- 阻塞：
- 明天最重要的 1-3 件事：
- 需要更新的项目记忆：
- 备注：
""",
    "WEEKLY_REVIEW.md": """# 每周复盘

## YYYY-WW
- 主要成果：
- 项目进展：
- 关键决策：
- 协作和干系人工作：
- 风险或债务：
- 下周重点：
- 可复用经验：
""",
    "MONTHLY_REVIEW.md": """# 月度复盘

## YYYY-MM
- 核心成果：
- 对业务/用户/团队的影响：
- 证据和指标：
- 关键决策及个人贡献：
- 经验：
- 失误或改进点：
- 下月策略：
- 可用于汇报的要点：
""",
    "IMPACT_LEDGER.md": """# 影响记录

| 日期 | 影响 | 证据 | 相关项目 | 备注 |
| --- | --- | --- | --- | --- |
""",
    "DECISION_HIGHLIGHTS.md": """# 决策亮点

| 日期 | 决策 | 个人贡献 | 证据 | 结果 |
| --- | --- | --- | --- | --- |
""",
    "LEARNING_LOG.md": """# 经验日志

| 日期 | 经验 | 触发来源 | 如何复用 |
| --- | --- | --- | --- |
""",
    "FEEDBACK_LOG.md": """# 反馈日志

| 日期 | 反馈 | 来源 | 后续动作 |
| --- | --- | --- | --- |
""",
    "REVIEW_BACKLOG.md": """# 复盘候选池

| 日期 | 候选事项 | 建议进入哪类复盘 | 原因 |
| --- | --- | --- | --- |
""",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="创建中文 PM 审查 project-memory 文件。")
    parser.add_argument("--path", default=".", help="项目或工作区路径。")
    parser.add_argument("--memory-root", default="project-memory", help="记忆文件夹名称。")
    parser.add_argument("--work-root", default="work-memory", help="工作复盘文件夹名称。")
    parser.add_argument(
        "--skip-work-memory",
        action="store_true",
        help="不创建独立的工作复盘记忆文件夹。",
    )
    parser.add_argument("--project-name", default="未命名 PM 项目")
    parser.add_argument("--force", action="store_true", help="覆盖已有文件。")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    memory = root / args.memory_root
    memory.mkdir(parents=True, exist_ok=True)
    work_memory = root / args.work_root

    created: list[str] = []
    skipped: list[str] = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    for filename, template in TEMPLATES.items():
        target = memory / filename
        if target.exists() and not args.force:
            skipped.append(filename)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            template.format(
                project_name=args.project_name,
                memory_root=args.memory_root,
                timestamp=timestamp,
            ),
            encoding="utf-8",
        )
        created.append(filename)

    work_created: list[str] = []
    work_skipped: list[str] = []
    if not args.skip_work_memory:
        work_memory.mkdir(parents=True, exist_ok=True)
        for filename, template in WORK_TEMPLATES.items():
            target = work_memory / filename
            if target.exists() and not args.force:
                work_skipped.append(filename)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(template, encoding="utf-8")
            work_created.append(filename)

    print(f"记忆目录：{memory}")
    print(f"已创建：{len(created)}")
    for item in created:
        print(f"  + {item}")
    if skipped:
        print(f"已跳过的现有文件：{len(skipped)}")
        for item in skipped:
            print(f"  = {item}")
    if not args.skip_work_memory:
        print(f"工作复盘目录：{work_memory}")
        print(f"已创建工作复盘文件：{len(work_created)}")
        for item in work_created:
            print(f"  + {item}")
        if work_skipped:
            print(f"已跳过的现有工作复盘文件：{len(work_skipped)}")
            for item in work_skipped:
                print(f"  = {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
