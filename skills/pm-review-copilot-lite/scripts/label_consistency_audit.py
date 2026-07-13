#!/usr/bin/env python3
"""使用紧凑默认值审计重复标注列，并输出中文报告。"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path


HINTS = ("label", "tag", "class", "prediction", "标签", "分类", "预测")


def norm(value: str) -> str:
    return " ".join((value or "").strip().split())


def esc(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def main() -> int:
    parser = argparse.ArgumentParser(description="审计重复标注的一致性。")
    parser.add_argument("input", help="输入 CSV 文件。")
    parser.add_argument("--id-column", default="id", help="样本 ID 列。")
    parser.add_argument("--label-columns", help="逗号分隔的标签列；省略时自动识别。")
    parser.add_argument("--output", help="报告输出路径；省略时打印到终端。")
    parser.add_argument("--top-n", type=int, default=15, help="最多展示的分歧样本。")
    parser.add_argument("--top-labels", type=int, default=10, help="最多展示的标签。")
    parser.add_argument("--top-pairs", type=int, default=10, help="最多展示的标签替代对。")
    parser.add_argument("--summary-only", action="store_true", help="只输出摘要。")
    args = parser.parse_args()

    with Path(args.input).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if args.id_column not in fields:
            raise SystemExit(f"缺少 ID 列：{args.id_column}")
        columns = [value.strip() for value in args.label_columns.split(",")] if args.label_columns else [
            name for name in fields if name != args.id_column and any(hint in name.lower() for hint in HINTS)
        ]
        if len(columns) < 2 or any(column not in fields for column in columns):
            raise SystemExit("至少需要两个有效标签列。")
        rows = list(reader)

    exact = 0
    complete: list[dict[str, object]] = []
    partial: list[dict[str, object]] = []
    label_counts: Counter[str] = Counter()
    disagreement_by_label: Counter[str] = Counter()
    pairs: Counter[tuple[str, str]] = Counter()
    for row in rows:
        labels = [norm(row.get(column, "")) for column in columns]
        non_empty = [label for label in labels if label]
        unique = sorted(set(non_empty))
        label_counts.update(non_empty)
        if len(unique) <= 1 and len(non_empty) == len(columns):
            exact += 1
            continue
        item = {"id": row.get(args.id_column, ""), "labels": labels}
        target = complete if len(unique) == len(non_empty) and len(unique) > 1 else partial
        target.append(item)
        disagreement_by_label.update(unique)
        for index, left in enumerate(unique):
            for right in unique[index + 1 :]:
                pairs[(left, right)] += 1

    total = len(rows)
    disagreements = total - exact
    rate = exact / total * 100 if total else 0.0
    lines = [
        "# 标注一致性审计",
        "",
        f"- 样本数：{total}",
        f"- 完全一致：{exact} / {total}（{rate:.1f}%）",
        f"- 分歧行：{disagreements}",
        f"- 完全分歧行：{len(complete)}",
    ]
    if not args.summary_only:
        lines.extend(["", "## 分歧集中度", "", "| 标签 | 出现次数 | 分歧行 |", "| --- | ---: | ---: |"])
        for label, count in disagreement_by_label.most_common(args.top_labels):
            lines.append(f"| {esc(label)} | {label_counts[label]} | {count} |")
        lines.extend(["", "## 高频替代关系", "", "| 标签 A | 标签 B | 行数 |", "| --- | --- | ---: |"])
        for (left, right), count in pairs.most_common(args.top_pairs):
            lines.append(f"| {esc(left)} | {esc(right)} | {count} |")
        lines.extend(["", "## 人工审查队列", "", "| 优先级 | 样本 ID | 标签 |", "| --- | --- | --- |"])
        for item in (complete + partial)[: args.top_n]:
            priority = "P1" if item in complete else "P2"
            labels = "; ".join(f"{column}={label or '<空>'}" for column, label in zip(columns, item["labels"]))
            lines.append(f"| {priority} | {esc(item['id'])} | {esc(labels)} |")
        if disagreements > args.top_n:
            lines.append(f"\n完整队列未展开：另有 {disagreements - args.top_n} 行；请读取保存的报告或提高 `--top-n`。")

    report = "\n".join(lines) + "\n"
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
