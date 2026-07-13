#!/usr/bin/env python3
"""默认生成风险优先的紧凑中文 PM 草稿差异报告。"""

from __future__ import annotations

import argparse
import difflib
import re
from pathlib import Path


RISK = re.compile(
    r"(指标|目标|基线|分母|口径|转化|留存|收入|成本|上线|发布|范围|依赖|负责人|时间|"
    r"风险|约束|必须|承诺|因为|导致|因此|确定|待定|tbd|metric|target|baseline|launch|"
    r"scope|dependency|owner|risk|constraint|must|because|therefore)",
    re.IGNORECASE,
)


def changed_lines(diff: list[str], prefix: str) -> list[str]:
    marker = "+++" if prefix == "+" else "---"
    return [line[1:] for line in diff if line.startswith(prefix) and not line.startswith(marker)]


def main() -> int:
    parser = argparse.ArgumentParser(description="比较两个 PM 草稿。")
    parser.add_argument("previous", help="上一版路径。")
    parser.add_argument("current", help="当前版路径。")
    parser.add_argument("--output", help="报告输出路径；省略时打印到终端。")
    parser.add_argument("--context", type=int, default=2, help="完整模式的上下文行数。")
    parser.add_argument("--mode", choices=("compact", "full"), default="compact", help="输出模式。")
    parser.add_argument("--max-changed-lines", type=int, default=160, help="紧凑模式最多展示的变更行。")
    args = parser.parse_args()

    previous = Path(args.previous).read_text(encoding="utf-8").splitlines()
    current = Path(args.current).read_text(encoding="utf-8").splitlines()
    diff = list(
        difflib.unified_diff(previous, current, fromfile=args.previous, tofile=args.current, lineterm="", n=args.context)
    )
    added = changed_lines(diff, "+")
    removed = changed_lines(diff, "-")
    risk_changes = [
        line for line in diff
        if line[:1] in {"+", "-"} and not line.startswith(("+++", "---")) and RISK.search(line[1:])
    ]

    lines = [
        "# 草稿差异审查",
        "",
        f"- 新增行：{len(added)}",
        f"- 删除行：{len(removed)}",
        f"- 命中风险词的变更行：{len(risk_changes)}",
        "",
        "## 变更内容",
        "",
    ]
    compact_changes = [
        line for line in diff
        if line[:1] in {"+", "-"} and not line.startswith(("+++", "---")) and line[1:].strip()
    ]
    if compact_changes:
        for line in compact_changes[: args.max_changed_lines]:
            marker = "⚠" if RISK.search(line[1:]) else "·"
            lines.append(f"- {marker} `{line[0]}` {line[1:]}")
        if len(compact_changes) > args.max_changed_lines:
            lines.append(
                f"- ... 另有 {len(compact_changes) - args.max_changed_lines} 行未展开；最终审计前请使用 `--mode full`"
            )
    else:
        lines.append("- 没有内容行变化。")

    if args.mode == "full":
        lines.extend(["", "## 新增内容", ""])
        lines.extend(f"- {line}" for line in added[:80] if line.strip())
        lines.extend(["", "## 删除内容", ""])
        lines.extend(f"- {line}" for line in removed[:80] if line.strip())
        lines.extend(["", "## 统一 Diff", "", "```diff"])
        lines.extend(diff[:300])
        if len(diff) > 300:
            lines.append(f"... 另有 {len(diff) - 300} 行 Diff 未展开")
        lines.append("```")

    report = "\n".join(lines) + "\n"
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
