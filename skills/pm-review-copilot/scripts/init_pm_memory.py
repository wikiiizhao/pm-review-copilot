#!/usr/bin/env python3
"""Create a PM review project-memory workspace."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


TEMPLATES: dict[str, str] = {
    "CONTEXT_MANIFEST.md": """# Context Manifest

## Project
- Name: {project_name}
- Owner:
- Memory root: `{memory_root}/`
- Documentation language:

## Read Order
Default hot path: `CONTEXT_MANIFEST.md`, `HUMAN_BRIEF.md`, `CURRENT_STATE.md`.

For resume or cross-project work:
1. `MEMORY_LIFECYCLE.md`
2. `RECOVERY_NOTES.md`
3. `HUMAN_BRIEF.md`
4. `USER_PREFERENCES.md` when style matters
5. `CURRENT_STATE.md`
6. relevant unresolved items in `PENDING_UPDATES.md`
7. relevant rows in `SOURCE_REGISTRY.md`
8. relevant `DECISION_LOG.md`
9. relevant high-confidence `EVIDENCE_LOG.md`
10. relevant `HYPOTHESIS_LAB.md`
11. relevant `REVIEW_LOG.md`, `LABEL_AUDIT.md`, or `MEMORY_UPDATE_LOG.md`

## Canonical Responsibilities
- User style and review preferences: `USER_PREFERENCES.md`
- Memory lifecycle policy and archive index: `MEMORY_LIFECYCLE.md`
- Current truth: `CURRENT_STATE.md`
- Candidate changes and unresolved stale-context items: `PENDING_UPDATES.md`
- Online source registry and snapshot freshness: `SOURCE_REGISTRY.md`
- Decisions and rationale: `DECISION_LOG.md`
- Evidence and source checks: `EVIDENCE_LOG.md`
- Evidence source excerpts: `evidence-sources/`
- Unverified ideas: `HYPOTHESIS_LAB.md`
- Human review surface: `HUMAN_BRIEF.md`
- PRD/strategy review history: `REVIEW_LOG.md`
- Labeling audit history: `LABEL_AUDIT.md`
- Manual memory refresh history: `MEMORY_UPDATE_LOG.md`
- Resume handoff: `RECOVERY_NOTES.md`

## Conflict Policy
Use this priority for current-truth conflicts:
1. `CURRENT_STATE.md`
2. latest relevant `DECISION_LOG.md`
3. latest relevant `EVIDENCE_LOG.md`
4. latest `RECOVERY_NOTES.md`
5. `HUMAN_BRIEF.md`
6. `HYPOTHESIS_LAB.md`

Report conflicts before merging them.

## Lifecycle Policy
- Default read statuses: `pinned`, `active`.
- Read `background` only when relevant.
- Do not read `archived`, `superseded`, or `deprecated` by default.
- Do not read work-review files during project reasoning unless explicitly asked.
- Do not delete durable memory without explicit user approval.

## Freshness Policy
- Tier 1 important outputs require a freshness check.
- More than 24 hours since the last memory update triggers a check for Tier 1 work.
- More than 72 hours plus Tier 1 work should pause final output until memory or sources are refreshed or confirmed.
- Unknown or stale source snapshots must be disclosed before final review conclusions.

## Ignore
- `.git/`
- `node_modules/`
- `dist/`
- `build/`
- `.cache/`
- `tmp/`
- generated exports unless explicitly requested
""",
    "MEMORY_LIFECYCLE.md": """# Memory Lifecycle

Use this file to keep project memory useful over time. Memory is not append-only: it should be promoted, downgraded, archived, or marked as superseded when the project changes.

## Status Definitions
| Status | Default read? | Meaning |
| --- | --- | --- |
| `pinned` | yes | Durable, high-value context that should stay top of mind. |
| `active` | yes | Current facts, decisions, evidence, assumptions, or risks relevant to ongoing work. |
| `background` | only if relevant | Useful history that should not consume default context. |
| `archived` | no | Historical material kept for traceability or audit. |
| `superseded` | no | Replaced by a newer fact, decision, metric definition, or artifact. |
| `deprecated` | no | Known stale or invalid for current work. |
| `needs_review` | no by default | Candidate for promotion, archive, or deletion; requires human confirmation. |

## Default Read Policy
- Read `pinned` and `active` memory relevant to the task.
- Read `background` memory only when it is semantically relevant or the user asks for history.
- Skip `archived`, `superseded`, and `deprecated` by default.

## Supersession Index
| Old item | Status | Replaced by | Reason | Date |
| --- | --- | --- | --- | --- |

## Archive Index
| Item | Source file | Reason archived | Date | Retrieval notes |
| --- | --- | --- | --- | --- |

## Lifecycle Review Log
### YYYY-MM-DD - Review title
- Trigger/source:
- Kept active:
- Downgraded to background:
- Marked superseded:
- Marked deprecated:
- Archived:
- Needs human review:
""",
    "USER_PREFERENCES.md": """# User Preferences

Use this file for the PM's working preferences. Do not treat preferences as project facts.

## Quick Setup Questions
Answer only what matters now.

1. Preferred language and tone:
2. Review style: strict | balanced | speed-first
3. Output length: concise | standard | detailed
4. What should always be called out?
5. What can usually be skipped?
6. Decision style: options first | recommendation first | risks first
7. Formatting preferences:
8. Recurring project context to remember:

## Current Preferences
- Language:
- Tone:
- Review strictness:
- Preferred summary shape:
- Tables: yes | no | only for audits
- Visual verdict: yes | no
- Human review tolerance:
- Always call out:
- Usually skip:
- Decision support style:

## Notes From Use
| Date | Preference learned | Source |
| --- | --- | --- |
""",
    "CURRENT_STATE.md": """# Current State

## Stable Facts
- 

## Metrics And Definitions
| Metric | Definition | Source | Last confirmed | Notes |
| --- | --- | --- | --- | --- |

## Active Operating Decisions
- 

## Current Context
- Current goal:
- Current phase:
- Main blocker:
- Next human decision:

## Constraints
- 

## Deprecated Or Retired
| Item | Replaced by | Reason | Date |
| --- | --- | --- | --- |
""",
    "PENDING_UPDATES.md": """# Pending Updates

Use this file for possible changes that may need a memory refresh. This is a candidate pool, not project truth.

## Unresolved
### PU-YYYYMMDD-001 - Title
```yaml
created_at:
source:
topic:
risk_level: low | medium | high
affects: fact | decision | metric | scope | timeline | owner | blocker | preference | evidence | hypothesis
status: unresolved | accepted | rejected | promoted | archived
suggested_target:
```
- Summary:
- Why it may matter:
- Needed confirmation:

## Resolved
| ID | Resolution | Target or reason | Date |
| --- | --- | --- | --- |
""",
    "SOURCE_REGISTRY.md": """# Source Registry

Use this file to track online sources, local snapshots, and freshness status. Treat online documents as source of truth and local Markdown files as snapshots.

## Sources
| Source ID | Name | Type | Online URL | Local snapshot | Last synced | Freshness | Max age | Last confirmed by | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Source Record Template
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
    "DECISION_LOG.md": """# Decision Log

## YYYY-MM-DD - Decision title
- Status: adopted | rejected | deferred | superseded
- Context:
- Options considered:
- Decision:
- Rationale:
- Risks:
- Revisit when:
- Links to evidence:
""",
    "EVIDENCE_LOG.md": """# Evidence Log

Record high-confidence evidence only. Do not store low- or medium-confidence evidence here.

## YYYY-MM-DD - Evidence title
- Source type: file | online_doc_snapshot | conversation | user_confirmation | dataset | external_link
- Source ref:
- Source timestamp:
- Source version:
- Quoted excerpt:
- Method:
- Finding:
- Confidence: high
- Verification status: verified | needs_review | unverifiable
- Limitations:
- Affects:
- Related hypotheses:
""",
    "evidence-sources/conversations/README.md": """# Conversation Evidence Sources

Store only conversation turns that support high-confidence evidence. Do not save full transcripts unless the user asks for audit-grade preservation.

## YYYY-MM-DD - Conversation title
- Project:
- Source: Codex thread | pasted transcript | meeting notes | other
- Captured by:
- Capture reason:
- Related evidence entries:

### turn-id
- Speaker:
- Time:
- Topic:
- Verbatim:
>

- Extracted evidence:
- Suggested target:
- Confidence: high
""",
    "HYPOTHESIS_LAB.md": """# Hypothesis Lab

## Raw Sparks
- [ ] Hypothesis:
  - Why it might matter:
  - How to test:

## Working Hypotheses
### HYP-001 - Title
- Status: open | testing | promoted | dropped
- Claim:
- Evidence needed:
- Objections:
- Revisit when:
""",
    "HUMAN_BRIEF.md": """# Human Brief

## Memory Freshness
- Last memory update:
- Pending updates: 0
- Relevant source snapshot risk: none | unknown | stale
- Recommended action before final output:

## Attention Summary
- Current goal:
- Biggest risk:
- Next decision needed:
- Review load: low | medium | high

## Tracked Threads
| Thread | Status | Next action or blocker | Source |
| --- | --- | --- | --- |

## Must Check
- 

## Recently Changed
- 
""",
    "REVIEW_LOG.md": """# Review Log

## YYYY-MM-DD - Artifact title
- Artifact:
- Verdict: 🟢 pass | 🟡 needs local confirmation | 🔴 do not ship
- Human review load: 🟢 low | 🟡 medium | 🔴 high
- One-line summary:

### Must Check
| Priority | Location | Issue | Why it matters | Suggested action |
| --- | --- | --- | --- | --- |

### Claim Audit
| Type | Location | Claim | Evidence status | Risk score | Risk basis | Action |
| --- | --- | --- | --- | --- | --- | --- |

### Memory Conflicts
| Location | Draft says | Memory says | Source file | Resolution |
| --- | --- | --- | --- | --- |

### Drift From Previous Version
| Change type | Previous | Current | Risk |
| --- | --- | --- | --- |
""",
    "LABEL_AUDIT.md": """# Label Audit

## YYYY-MM-DD - Dataset or taxonomy
- Dataset:
- Label definition version:
- Runs compared:
- Exact agreement:
- Human review count:

### High-Risk Disagreements
| Sample ID | Labels | Risk reason | Suggested reviewer action |
| --- | --- | --- | --- |

### Taxonomy Issues
| Label pair | Symptom | Suggested definition change |
| --- | --- | --- |
""",
    "MEMORY_UPDATE_LOG.md": """# Memory Update Log

Use this log only for manual, user-triggered memory refreshes.

## YYYY-MM-DD HH:MM - Manual update
- Trigger/source:
- Files read:
- Files changed:
- Facts promoted:
- Evidence accepted:
- Hypotheses kept open:
- Pending updates resolved or left open:
- Conflicts or stale items found:
- Source snapshots checked:
- Lifecycle changes proposed or applied:
- Skipped as not durable:
- Next recommended refresh point:
""",
    "RECOVERY_NOTES.md": """# Recovery Notes

## {timestamp}
- What changed: PM memory workspace initialized.
- What is true now:
- What is blocked:
- Next action:
- Files to read first: `CONTEXT_MANIFEST.md`, `HUMAN_BRIEF.md`, `CURRENT_STATE.md`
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
    "WORK_MANIFEST.md": """# Work Review Manifest

Use `work-memory/` for personal work review, not project truth. Do not read this folder during project reasoning unless the user asks for a daily, weekly, or monthly work review.

## Report Files
- Daily log: `DAILY_LOG.md`
- Weekly review: `WEEKLY_REVIEW.md`
- Monthly review: `MONTHLY_REVIEW.md`
- Impact ledger: `IMPACT_LEDGER.md`
- Decision highlights: `DECISION_HIGHLIGHTS.md`
- Learning log: `LEARNING_LOG.md`
- Feedback log: `FEEDBACK_LOG.md`
- Review backlog: `REVIEW_BACKLOG.md`
""",
    "DAILY_LOG.md": """# Daily Log

## YYYY-MM-DD
- Main progress:
- Key decisions or tradeoffs:
- Blockers:
- Tomorrow's top 1-3 priorities:
- Project memory updates needed:
- Notes:
""",
    "WEEKLY_REVIEW.md": """# Weekly Review

## YYYY-WW
- Main accomplishments:
- Project progress:
- Key decisions:
- Collaboration and stakeholder work:
- Risks or debt:
- Next-week priorities:
- Reusable lessons:
""",
    "MONTHLY_REVIEW.md": """# Monthly Review

## YYYY-MM
- Core outcomes:
- Business/user/team impact:
- Evidence and metrics:
- Key decisions and personal contribution:
- Lessons:
- Misses or improvements:
- Next-month strategy:
- Review-ready bullets:
""",
    "IMPACT_LEDGER.md": """# Impact Ledger

| Date | Impact | Evidence | Related project | Notes |
| --- | --- | --- | --- | --- |
""",
    "DECISION_HIGHLIGHTS.md": """# Decision Highlights

| Date | Decision | User contribution | Evidence | Outcome |
| --- | --- | --- | --- | --- |
""",
    "LEARNING_LOG.md": """# Learning Log

| Date | Learning | Trigger | How to reuse |
| --- | --- | --- | --- |
""",
    "FEEDBACK_LOG.md": """# Feedback Log

| Date | Feedback | Source | Follow-up |
| --- | --- | --- | --- |
""",
    "REVIEW_BACKLOG.md": """# Review Backlog

| Date | Candidate item | Suggested report | Reason |
| --- | --- | --- | --- |
""",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Create PM review project-memory files.")
    parser.add_argument("--path", default=".", help="Project/workspace path.")
    parser.add_argument("--memory-root", default="project-memory", help="Memory folder name.")
    parser.add_argument("--work-root", default="work-memory", help="Work review folder name.")
    parser.add_argument(
        "--skip-work-memory",
        action="store_true",
        help="Do not create the separate work-review memory folder.",
    )
    parser.add_argument("--project-name", default="Untitled PM project")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files.")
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

    print(f"Memory root: {memory}")
    print(f"Created: {len(created)}")
    for item in created:
        print(f"  + {item}")
    if skipped:
        print(f"Skipped existing files: {len(skipped)}")
        for item in skipped:
            print(f"  = {item}")
    if not args.skip_work_memory:
        print(f"Work memory root: {work_memory}")
        print(f"Work files created: {len(work_created)}")
        for item in work_created:
            print(f"  + {item}")
        if work_skipped:
            print(f"Skipped existing work files: {len(work_skipped)}")
            for item in work_skipped:
                print(f"  = {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
