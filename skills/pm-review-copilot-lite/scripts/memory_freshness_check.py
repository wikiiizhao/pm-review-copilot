#!/usr/bin/env python3
"""确定性输出紧凑的中文 PM 记忆新鲜度状态。"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path


DATE = re.compile(r"(20\d{2}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2}))?")


def newest_date(paths: list[Path]) -> datetime | None:
    found: list[datetime] = []
    for path in paths:
        if not path.exists():
            continue
        for match in DATE.finditer(path.read_text(encoding="utf-8")):
            value = match.group(1) + (" " + match.group(2) if match.group(2) else " 00:00")
            found.append(datetime.strptime(value, "%Y-%m-%d %H:%M"))
    return max(found) if found else None


def count_pending(path: Path) -> dict[str, int]:
    counts = {"low": 0, "medium": 0, "high": 0}
    if not path.exists():
        return counts
    text = path.read_text(encoding="utf-8").lower()
    unresolved = re.split(r"##\s*(?:resolved|已解决)", text, maxsplit=1)[0]
    chinese = {"low": "低", "medium": "中", "high": "高"}
    for level in counts:
        english_count = len(re.findall(rf"risk_level\s*:\s*{level}\b", unresolved))
        chinese_count = len(re.findall(rf"风险级别\s*[：:]\s*{chinese[level]}(?:风险)?", unresolved))
        counts[level] = english_count + chinese_count
    return counts


def source_ids(path: Path, statuses: tuple[str, ...]) -> list[str]:
    if not path.exists():
        return []
    ids: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        lowered = line.lower()
        if not any(status in lowered for status in statuses):
            continue
        if line.lstrip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if cells and cells[0].lower() not in {"---", "id", "source id"}:
                ids.append(cells[0])
        else:
            ids.append("未结构化来源")
    return sorted(set(ids))


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 PM 项目记忆新鲜度。")
    parser.add_argument("memory_root", help="项目记忆目录。")
    parser.add_argument("--tier", type=int, choices=(1, 2), default=1, help="任务层级。")
    parser.add_argument("--now", help="固定评测时间：YYYY-MM-DD HH:MM。")
    parser.add_argument("--final", action="store_true", help="输出为对外或最终版本。")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="输出格式。")
    args = parser.parse_args()

    root = Path(args.memory_root)
    now = datetime.strptime(args.now, "%Y-%m-%d %H:%M") if args.now else datetime.now()
    latest = newest_date([root / "HUMAN_BRIEF.md", root / "MEMORY_UPDATE_LOG.md"])
    age_hours = round((now - latest).total_seconds() / 3600, 1) if latest else None
    pending = count_pending(root / "PENDING_UPDATES.md")
    stale = source_ids(root / "SOURCE_REGISTRY.md", ("stale", "过期"))
    unknown = source_ids(root / "SOURCE_REGISTRY.md", ("unknown", "未知"))

    status = "绿色"
    if pending["high"] or stale:
        status = "红色"
    elif args.final and unknown:
        status = "红色"
    elif pending["medium"] or unknown or age_hours is None or (age_hours > 24 and args.tier == 1):
        status = "黄色"
    if age_hours is not None and age_hours > 72 and args.tier == 1:
        status = "红色" if args.final else "黄色"

    reasons: list[str] = []
    if pending["high"]:
        reasons.append(f"高风险待更新={pending['high']}")
    if pending["medium"]:
        reasons.append(f"中风险待更新={pending['medium']}")
    if stale:
        reasons.append(f"过期来源={','.join(stale)}")
    if unknown:
        reasons.append(f"未知来源={','.join(unknown)}")
    if age_hours is None:
        reasons.append("最近更新时间=未知")
    elif age_hours > 72 and args.tier == 1:
        reasons.append(f"已超过72小时={age_hours}")
    elif age_hours > 24 and args.tier == 1:
        reasons.append(f"记忆年龄小时={age_hours}")

    payload = {
        "状态": status,
        "最近更新": latest.strftime("%Y-%m-%d %H:%M") if latest else None,
        "年龄小时": age_hours,
        "待更新": pending,
        "过期来源": stale,
        "未知来源": unknown,
        "原因": reasons or ["当前"],
    }
    if args.format == "json":
        print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    else:
        icon = {"绿色": "🟢", "黄色": "🟡", "红色": "🔴"}[status]
        print(f"{icon} {status} | {'；'.join(payload['原因'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
