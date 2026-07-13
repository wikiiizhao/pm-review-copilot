#!/usr/bin/env python3
"""创建轻量中文 PM 项目记忆目录。"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


CORE = {
    "CONTEXT_MANIFEST.md": """# 上下文清单

- 项目：{project_name}
- 记忆目录：`{memory_root}/`
- 最近确认：

## 热路径
1. `HUMAN_BRIEF.md`
2. 当前事实、指标、约束或决策相关时读取 `CURRENT_STATE.md`
3. 只读取相关待更新项、来源行和日志条目

## 规范文件
- 当前事实：`CURRENT_STATE.md`
- 候选变化：`PENDING_UPDATES.md`
- 人工关注：`HUMAN_BRIEF.md`
- 手动更新轨迹：`MEMORY_UPDATE_LOG.md`

## 规则
- 读取相关有效记忆；默认跳过已归档、已替代和已废弃内容。
- 解决冲突前先报告。
- 未经明确批准，不删除长期记忆。
""",
    "CURRENT_STATE.md": """# 当前状态

## 稳定事实

## 指标与定义
| 指标 | 定义 | 来源 | 最近确认 | 备注 |
| --- | --- | --- | --- | --- |

## 有效决策与约束

## 当前上下文
- 目标：
- 阶段：
- 阻塞：
- 下一项人工决策：
""",
    "HUMAN_BRIEF.md": """# 人工简报

## 新鲜度
- 最近记忆更新：
- 中高风险待更新项：0
- 相关来源风险：无

## 需要关注
- 最大风险：
- 下一项决策：
- 最近变化：
""",
    "PENDING_UPDATES.md": """# 待更新项

本文件不是项目事实来源。

## 未解决

## 已解决
| ID | 处理结果 | 目标/原因 | 日期 |
| --- | --- | --- | --- |
""",
    "MEMORY_UPDATE_LOG.md": """# 记忆更新日志

按时间倒序记录手动更新，只写非空类别。
""",
    ".contextignore": """.git/
node_modules/
dist/
build/
.cache/
tmp/
generated/
exports/
""",
}


EXTENDED = {
    "MEMORY_LIFECYCLE.md": """# 记忆生命周期

状态：pinned、active、background、archived、superseded、deprecated、needs_review。

## 替代索引
| 旧内容 | 替代内容 | 原因 | 日期 |
| --- | --- | --- | --- |

## 归档索引
| 内容 | 来源 | 原因 | 日期 | 恢复说明 |
| --- | --- | --- | --- | --- |
""",
    "SOURCE_REGISTRY.md": """# 来源登记

| ID | 名称 | 类型 | URL | 本地快照 | 最近同步 | 新鲜度 | 最大时效 | 确认人 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
""",
    "DECISION_LOG.md": """# 决策日志

## YYYY-MM-DD — 决策
- 状态：
- 背景：
- 决策：
- 理由：
- 风险/复审条件：
- 证据：
""",
    "EVIDENCE_LOG.md": """# 证据日志

只记录已核验的高置信证据。

## YYYY-MM-DD — 发现
- 来源/类型/版本：
- 方法：
- 发现：
- 限制：
- 核验状态：
- 影响内容：
""",
    "HYPOTHESIS_LAB.md": """# 假设实验室

## 有效假设
### HYP-001 — 标题
- 主张：
- 所需证据：
- 反对意见：
- 状态：open
""",
    "REVIEW_LOG.md": """# 审查日志

只保存用户要求记录或具有长期价值的审查。
""",
    "LABEL_AUDIT.md": """# 标注审计

记录一致率、高风险分歧、标签边界问题和下一动作。
""",
    "RECOVERY_NOTES.md": """# 恢复记录

## {timestamp}
- 变化：项目记忆目录已初始化
- 当前事实：
- 阻塞：
- 下一动作：
""",
    "USER_PREFERENCES.md": """# 用户偏好

- 语言/语气：中文
- 审查严格度：
- 输出长度：
- 必须提示：
- 通常省略：
- 决策支持方式：
""",
}


WORK = {
    "WORK_MANIFEST.md": "# 工作复盘清单\n\n工作复盘记忆不是项目事实。\n",
    "DAILY_LOG.md": "# 日复盘\n\n",
    "WEEKLY_REVIEW.md": "# 周复盘\n\n",
    "MONTHLY_REVIEW.md": "# 月复盘\n\n",
    "IMPACT_LEDGER.md": "# 影响记录\n\n| 日期 | 影响 | 证据 | 项目 |\n| --- | --- | --- | --- |\n",
    "DECISION_HIGHLIGHTS.md": "# 决策亮点\n\n| 日期 | 决策 | 个人贡献 | 证据 | 结果 |\n| --- | --- | --- | --- | --- |\n",
    "LEARNING_LOG.md": "# 经验记录\n\n| 日期 | 经验 | 触发 | 复用方式 |\n| --- | --- | --- | --- |\n",
    "FEEDBACK_LOG.md": "# 反馈记录\n\n| 日期 | 反馈 | 来源 | 后续动作 |\n| --- | --- | --- | --- |\n",
}


def write_templates(root: Path, templates: dict[str, str], values: dict[str, str], force: bool) -> tuple[list[str], list[str]]:
    created: list[str] = []
    skipped: list[str] = []
    for name, template in templates.items():
        target = root / name
        if target.exists() and not force:
            skipped.append(name)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(template.format(**values), encoding="utf-8")
        created.append(name)
    return created, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description="创建轻量中文 PM 项目记忆。")
    parser.add_argument("--path", default=".", help="项目工作区路径。")
    parser.add_argument("--memory-root", default="project-memory", help="项目记忆目录名。")
    parser.add_argument("--work-root", default="work-memory", help="工作复盘目录名。")
    parser.add_argument("--project-name", default="未命名 PM 项目", help="项目名称。")
    parser.add_argument("--extended", action="store_true", help="同时创建可选项目日志。")
    parser.add_argument("--with-work-memory", action="store_true", help="创建可选工作复盘记忆。")
    parser.add_argument("--force", action="store_true", help="覆盖已有文件。")
    args = parser.parse_args()

    workspace = Path(args.path).expanduser().resolve()
    memory = workspace / args.memory_root
    memory.mkdir(parents=True, exist_ok=True)
    values = {
        "project_name": args.project_name,
        "memory_root": args.memory_root,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    created, skipped = write_templates(memory, CORE, values, args.force)
    if args.extended:
        extra_created, extra_skipped = write_templates(memory, EXTENDED, values, args.force)
        created.extend(extra_created)
        skipped.extend(extra_skipped)

    print(f"项目记忆目录：{memory}")
    print(f"已创建：{len(created)}（{', '.join(created) or '无'}）")
    print(f"已跳过：{len(skipped)}")

    if args.with_work_memory:
        work = workspace / args.work_root
        work.mkdir(parents=True, exist_ok=True)
        work_created, work_skipped = write_templates(work, WORK, values, args.force)
        print(f"工作复盘目录：{work}")
        print(f"已创建工作文件：{len(work_created)}（{', '.join(work_created) or '无'}）")
        print(f"已跳过工作文件：{len(work_skipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
