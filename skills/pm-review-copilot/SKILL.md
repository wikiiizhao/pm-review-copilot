---
name: pm-review-copilot
description: PM-focused project memory, scenario routing, freshness checks, source snapshot tracking, memory lifecycle management, manual update workflow, tiered review modes, claim risk scoring, work reviews, and review-gate system for Agent-assisted PRDs, strategy docs, data insight writeups, and labeling tasks. Use when the user explicitly asks to set up, update, compact, archive, or resume durable project memory, check whether memory or document snapshots are stale before important PM outputs, audit long Agent outputs for hallucination or unsupported claims, compare revised PRD/strategy drafts, identify human-review hotspots, audit evidence provenance, generate daily/weekly/monthly work reviews, or check consistency across repeated model labeling runs.
---

# PM Review Copilot

Use this skill to move a PM from "read everything the Agent wrote" to "review only the risky, conflicting, or decision-changing parts."

The skill combines project-memory discipline from Project Butler, RecallLoom, project-memory-skill, Memory Bank, and ProjectMem with PM-specific review gates for PRDs, strategy documents, data insights, and labeling workflows.

This skill is not automatic. It does not watch files, run on a schedule, or trigger itself after every Agent response. Freshness checks are guardrails inside an invoked workflow, not background sync. Use this skill when the user explicitly asks to initialize memory, update memory, resume from memory, check memory freshness, review an artifact, audit labels, or generate work-review reports.

## Core Rule

Capture broadly. Promote narrowly. Review by exception.

- Keep durable project facts in files, not chat memory.
- Separate stable facts, decisions, hypotheses, evidence, review findings, and labeling audits.
- Never promote a hypothesis into current truth without evidence, a cited source, or an explicit user decision.
- Treat project memory as a lifecycle, not an append-only dump: keep active memory small, archive stale memory, and preserve traceability.
- Do not ask the human to reread the whole artifact when a structured risk report will do.
- Make the review result visually scannable before the detailed tables.
- Respect the user's recorded working style and review preferences when shaping summaries.
- Default read small, route before reading, and load details only on demand.
- Let the Agent detect stale context, but do not let it silently replace project truth.
- Capture possible changes broadly in pending updates; promote only confirmed, high-confidence, traceable material into current truth.
- Record only high-confidence evidence in `EVIDENCE_LOG.md`. Keep lower-confidence material in `PENDING_UPDATES.md` or `HYPOTHESIS_LAB.md`.

## Scenario Routing

Use this table before reading memory. "First read" is the default minimum read set, not a checklist. "Writable files" is the allowed destination set for that workflow, not a requirement to edit every file.

| User intent | Workflow | First read | Writable files | Freshness requirement | Output format |
| --- | --- | --- | --- | --- | --- |
| Initialize durable PM memory | Memory setup | Existing `CONTEXT_MANIFEST.md` only if a memory folder already exists | Full `project-memory/` layout, optional `work-memory/` | Skip unless importing current sources | Setup summary, created files, minimal preference questions |
| Resume a project or recover context | Recovery | `CONTEXT_MANIFEST.md`, `MEMORY_LIFECYCLE.md`, `RECOVERY_NOTES.md`, `HUMAN_BRIEF.md`, `USER_PREFERENCES.md`, `CURRENT_STATE.md`, relevant pending/source rows | Usually none; `HUMAN_BRIEF.md`, `PENDING_UPDATES.md`, or `RECOVERY_NOTES.md` only when user asks to update | Check if an important output follows | Orientation brief, current risks, next human decision |
| Check whether context is stale | Freshness check | Lightweight freshness set only | None by default; do not mutate memory during a check | This is the freshness workflow | 🟢/🟡/🔴 freshness result, reason, recommended next step |
| Update or sync project memory manually | Manual memory update | Manifest, lifecycle, preferences, brief, current state, pending updates, relevant source rows and logs | Route by Write Routing plus `MEMORY_UPDATE_LOG.md`; refresh `HUMAN_BRIEF.md` if needed | Check relevant source freshness before promoting current truth | Update plan, changed files, promoted facts, unresolved items |
| Compact, archive, or clean project memory | Lifecycle management | Manifest, lifecycle, brief, current state, related logs with stale or duplicate material | `MEMORY_LIFECYCLE.md`, affected memory files, `MEMORY_UPDATE_LOG.md` | Check only if the cleanup affects important current output | Proposed lifecycle changes first, then applied changes after approval |
| Review a PRD, strategy, insight memo, or long plan | PM review gate | Artifact, hot-path memory, relevant pending/source rows, relevant decisions/evidence/hypotheses | `REVIEW_LOG.md` only when the user asks to save the audit or it affects future work | Tier 1 or Tier 2 based on artifact importance | Verdict, review load, must-check table, claim audit, conflicts, drift |
| Review a revised draft | Diff review | Old draft, new draft, hot-path memory, relevant decisions/evidence | `REVIEW_LOG.md` when useful | Same tier as the artifact being reviewed | Added/removed risk, changed metrics, deleted constraints, drift table |
| Audit repeated labeling outputs | Labeling consistency audit | Dataset/report, label definitions, relevant metric or decision context | `LABEL_AUDIT.md`; `PENDING_UPDATES.md` for unresolved taxonomy questions | Usually skip; check if labels feed important metrics or decisions | Agreement rate, high-risk disagreements, taxonomy issues |
| Generate daily, weekly, or monthly work review | Work review | Relevant `work-memory/` files, recent memory update/review logs, user notes | `work-memory/` files, optionally `REVIEW_BACKLOG.md` | Tier 1 for stakeholder-facing weekly/monthly reports | Daily/weekly/monthly review with impact, risks, next focus |
| End a meaningful session | Session handoff | Current task context, `HUMAN_BRIEF.md`, changed memory files | `RECOVERY_NOTES.md`; `HUMAN_BRIEF.md` if state changed | Check only if handoff includes important current claims | Handoff note or prompt asking whether to update memory |

## Memory Layout

Prefer a `project-memory/` directory in the project or document workspace. If an older `pm-memory/` directory already exists, treat it as a legacy memory root and ask before migrating or renaming it. Always record the chosen location in `CONTEXT_MANIFEST.md`.

Default files:

- `CONTEXT_MANIFEST.md`: map of memory files, read order, source-of-truth rules, lifecycle rules, ignore rules.
- `MEMORY_LIFECYCLE.md`: memory status definitions, active read policy, archive/supersession index, lifecycle review log.
- `USER_PREFERENCES.md`: PM working style, output preferences, review tolerance, decision style.
- `CURRENT_STATE.md`: confirmed current facts, metrics, constraints, active operating decisions.
- `PENDING_UPDATES.md`: candidate changes, stale-context warnings, and unresolved update items. This is not a source of truth.
- `SOURCE_REGISTRY.md`: online document/source registry, local snapshot paths, freshness status, and sync history.
- `DECISION_LOG.md`: decisions, rejected options, rationale, risks, revisit conditions.
- `HYPOTHESIS_LAB.md`: unverified ideas, assumptions, possible explanations, unresolved questions.
- `EVIDENCE_LOG.md`: high-confidence data checks, research findings, source links, methods, and limitations.
- `evidence-sources/`: supporting excerpts for high-confidence evidence, especially conversation evidence.
- `HUMAN_BRIEF.md`: short orientation for the PM; current goal, blockers, risks, next human decision.
- `REVIEW_LOG.md`: PRD/strategy review reports and claim audits.
- `LABEL_AUDIT.md`: labeling consistency audits and label-definition issues.
- `MEMORY_UPDATE_LOG.md`: manual memory refreshes, sources processed, files changed, lifecycle changes, skipped items.
- `RECOVERY_NOTES.md`: newest-first session handoff.

Optional separate work-review memory:

- `work-memory/WORK_MANIFEST.md`: work-review read policy and report index.
- `work-memory/DAILY_LOG.md`: daily work notes and next-day focus.
- `work-memory/WEEKLY_REVIEW.md`: weekly accomplishments, decisions, risks, and next priorities.
- `work-memory/MONTHLY_REVIEW.md`: monthly impact summary and review-ready bullets.
- `work-memory/IMPACT_LEDGER.md`: impact evidence for monthly reports, performance reviews, or promotion packets.
- `work-memory/DECISION_HIGHLIGHTS.md`: notable decisions and the user's contribution.
- `work-memory/LEARNING_LOG.md`: reusable lessons and personal operating insights.
- `work-memory/FEEDBACK_LOG.md`: feedback received and follow-up actions.
- `work-memory/REVIEW_BACKLOG.md`: candidates for future daily, weekly, or monthly reflection.

Use `scripts/init_pm_memory.py` to create this layout.

## Read Order

Read only what the task needs. Do not turn the memory folder into a checklist.

Default read small, route before reading, load details only on demand.

Default hot-path files:

1. `CONTEXT_MANIFEST.md`
2. `HUMAN_BRIEF.md`
3. `CURRENT_STATE.md`
4. `USER_PREFERENCES.md` only when output style or working preferences matter
5. `PENDING_UPDATES.md` unresolved summary only before important outputs or freshness checks

For resume or cross-project work, read in this order:

1. `CONTEXT_MANIFEST.md`
2. `MEMORY_LIFECYCLE.md`
3. `RECOVERY_NOTES.md`
4. `HUMAN_BRIEF.md`
5. `USER_PREFERENCES.md`
6. `CURRENT_STATE.md`
7. relevant `PENDING_UPDATES.md` unresolved items
8. relevant `SOURCE_REGISTRY.md` rows when online documents or source snapshots matter
9. latest relevant `pinned` or `active` entries in `DECISION_LOG.md`
10. latest relevant `pinned` or `active` entries in `EVIDENCE_LOG.md`
11. relevant `active` hypotheses in `HYPOTHESIS_LAB.md`
12. latest relevant `REVIEW_LOG.md`, `LABEL_AUDIT.md`, or `MEMORY_UPDATE_LOG.md`

Default read policy:

- Always read `pinned` and `active` memory that is relevant to the task.
- Read `background` memory only when it is semantically relevant or the user asks for history.
- Do not read `archived`, `superseded`, or `deprecated` entries by default; consult them only for audits, disputes, historical reconstruction, or explicit user requests.
- Do not read full `DECISION_LOG.md`, `EVIDENCE_LOG.md`, `REVIEW_LOG.md`, `MEMORY_LIFECYCLE.md`, or work-review logs by default.
- Do not read `work-memory/` during project reasoning unless the user asks for daily, weekly, or monthly work review.
- If a file has not adopted lifecycle metadata yet, treat its current-truth sections as `active` and old logs as `background` until the next lifecycle review.

When two project memories are relevant, read both manifests and briefs first, then compare current facts, decisions, metrics, and open questions before drafting.

## Write Routing

Before editing memory files, state a short update plan: which files will change, why, and which relevant files will not be touched. For one obvious file update, one sentence is enough.

Route new information by status:

| Material | Canonical target |
| --- | --- |
| Confirmed current fact, metric definition, constraint, active rule | `CURRENT_STATE.md` |
| Candidate change, unresolved stale-context item, possible update | `PENDING_UPDATES.md` |
| Online document, local snapshot, source freshness status | `SOURCE_REGISTRY.md` |
| Product or strategy decision and rationale | `DECISION_LOG.md` |
| High-confidence data check, experiment, user research, source-backed finding | `EVIDENCE_LOG.md` |
| Verbatim conversation excerpt or source excerpt supporting evidence | `evidence-sources/` |
| Unverified assumption, open explanation, risky inference | `HYPOTHESIS_LAB.md` |
| Human-facing summary, blocker, next decision | `HUMAN_BRIEF.md` |
| PRD/strategy review result, claim audit, hallucination risk | `REVIEW_LOG.md` |
| Labeling run agreement, disagreement samples, taxonomy issues | `LABEL_AUDIT.md` |
| User working style, output format preference, review tolerance | `USER_PREFERENCES.md` |
| Lifecycle status change, archive index, supersession index, default-read exclusion | `MEMORY_LIFECYCLE.md` |
| Manual memory refresh summary, processed source list, skipped items | `MEMORY_UPDATE_LOG.md` |
| End-of-session handoff | `RECOVERY_NOTES.md` |
| Daily, weekly, or monthly personal work reflection | `work-memory/` |

Do not duplicate the same full entry across files. Link or summarize when navigation needs it.

## Promotion Rules

Do not promote anything from `HYPOTHESIS_LAB.md` to `CURRENT_STATE.md` unless at least one condition is true:

- Evidence is recorded in `EVIDENCE_LOG.md`.
- The user explicitly confirms the assumption.
- A decision is recorded in `DECISION_LOG.md`.
- The claim cites an external or internal source supplied in the task.

When promoting, mark the hypothesis as promoted and link the new canonical location.

Only high-confidence evidence belongs in `EVIDENCE_LOG.md`. Do not record low- or medium-confidence material as evidence; route it to `PENDING_UPDATES.md` or `HYPOTHESIS_LAB.md` instead. Treat an Agent's prior summary as a clue, not evidence, unless it includes a verifiable source excerpt or the user reconfirms it.

Conversation-derived evidence may be promoted only when it includes a speaker, timestamp or turn marker, source reference, and a short verbatim excerpt. If no transcript or excerpt is available, mark the item as `needs_review` in `PENDING_UPDATES.md` and do not promote it to current truth.

## Freshness Check

Use a freshness check to decide whether project memory and source snapshots are current enough for an important output. A freshness check is not a memory update.

Important-output tiers:

| Tier | Check rule | Examples |
| --- | --- | --- |
| Tier 1 | Always run a freshness check | PRD/MRD, strategy, roadmap, review material, weekly/monthly report, retrospective, final draft, stakeholder-facing summary, recommendation, priority, decision, risk judgment, metric interpretation, current status, scope, blocker, owner, timeline, launch criteria, or a task asking for latest/current/recent context. |
| Tier 2 | Run only when memory is older than 24 hours or pending updates exist | Drafts, brainstorming with business judgment, meeting-note extraction, PRD wording changes that should not alter facts, internal notes. |
| Tier 3 | Skip by default | Pure copyediting, translation, formatting conversion, generic explanation, user explicitly says to use only current input, or PM-irrelevant code/script work. |

Time and source thresholds:

- More than 24 hours since the last memory update triggers a check for Tier 1 outputs, but does not force an update.
- More than 72 hours since the last memory update plus a Tier 1 task is high risk; recommend a refresh before final output.
- More than 7 days since the last memory update plus a summary, planning, or judgment task requires a strong refresh warning.
- Any unresolved medium- or high-risk item in `PENDING_UPDATES.md` requires a check.
- Any relevant source with `freshness_status: unknown` or `freshness_status: stale` requires a check before review or final output.

Lightweight freshness check may inspect only:

1. `CONTEXT_MANIFEST.md`
2. `HUMAN_BRIEF.md` freshness, current-goal, and risk sections
3. `PENDING_UPDATES.md` unresolved summaries
4. relevant `SOURCE_REGISTRY.md` rows
5. the latest entry in `MEMORY_UPDATE_LOG.md`

Do not read full decision, evidence, review, lifecycle, archive, or work-review files during a lightweight freshness check unless the check finds a concrete reason.

Freshness result:

| Result | Criteria | Action |
| --- | --- | --- |
| 🟢 Fresh | Last update is within 24 hours, no unresolved medium/high pending updates, relevant sources are current, and no stale risk is recorded. | Continue. |
| 🟡 Possibly stale | Last update is older than 24 hours, relevant source freshness is unknown, low-risk pending updates exist, or a local PRD snapshot has not been confirmed within its allowed freshness window. | Warn briefly; continue only as draft or with a caveat. Do not claim final certainty. |
| 🔴 Stale / blocked | Last update is older than 72 hours for Tier 1 work, a relevant source is stale, high-risk pending updates exist, current input conflicts with current state, or the user asks for final/stakeholder-facing output while source freshness is unknown. | Pause final output. Recommend memory refresh, source sync, or user confirmation. Offer a clearly labeled draft if useful. |

## Source Snapshot Management

Use `SOURCE_REGISTRY.md` when project truth lives in online documents such as Feishu/Lark, Notion, Google Docs, Confluence, or similar systems. Treat the online document as the source of truth and the local Markdown file as a snapshot.

Record each source with:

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

Before reviewing or summarizing a document snapshot, check the relevant source row. If freshness is unknown or stale, warn the user before producing final conclusions.

## Evidence Attribution

`EVIDENCE_LOG.md` is for high-confidence evidence only. Every entry should include source type, source reference, method, finding, limitations, affected memory, and verification status.

Recommended evidence fields:

```yaml
source_type: file | online_doc_snapshot | conversation | user_confirmation | dataset | external_link
source_ref:
source_timestamp:
source_version:
quoted_excerpt:
captured_by:
verification_status: verified | needs_review | unverifiable
```

For conversation evidence, store the supporting excerpt under `evidence-sources/conversations/` and link to it from `EVIDENCE_LOG.md`. Store only the relevant turns by default, not the whole transcript. Save a full transcript only when the user asks for audit-grade preservation.

## Work Review

Use `work-memory/` for personal work review, not project truth. Do not read it during normal project reasoning unless the user asks for daily, weekly, or monthly work review.

Daily review focuses on what moved today, blockers, decisions, next actions, and memory updates that may be needed.

Weekly review rolls up accomplishments, project progress, key decisions, collaboration, risks, next-week priorities, and reusable lessons.

Monthly review rolls up impact, evidence, key contributions, decisions, lessons, misses, next-month strategy, and review-ready bullet points.

## Memory Lifecycle Management

Use lifecycle management when the user asks to "compact memory", "archive stale memory", "整理 project-memory", "reduce memory bloat", "clean up old memory", or when a manual update finds stale, duplicated, superseded, or no-longer-relevant information.

Lifecycle statuses:

| Status | Default read? | Meaning |
| --- | --- | --- |
| `pinned` | yes | Stable, high-value context that should stay top of mind, such as product principles, hard constraints, key metric definitions, or durable user preferences. |
| `active` | yes | Current facts, decisions, evidence, open assumptions, or risks relevant to ongoing work. |
| `background` | only if relevant | Useful history that can support retrieval, but should not consume default context. |
| `archived` | no | Historical material retained for traceability, audit, or handoff, but not used for current reasoning by default. |
| `superseded` | no | Replaced by a newer fact, decision, metric definition, or artifact. Must link to the replacement. |
| `deprecated` | no | Known stale or invalid for current work. Keep the record, but do not use it as evidence. |
| `needs_review` | no by default | Candidate for promotion, archive, or deletion; requires human confirmation. |

Lifecycle metadata for durable entries:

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

Lifecycle review workflow:

1. Read `CONTEXT_MANIFEST.md`, `MEMORY_LIFECYCLE.md`, `HUMAN_BRIEF.md`, `CURRENT_STATE.md`, and only the logs that may contain stale or duplicated material.
2. Produce a proposed lifecycle change list before editing:
   - keep as `pinned` or `active`
   - downgrade to `background`
   - mark as `superseded`
   - mark as `deprecated`
   - move to `archived`
   - mark as `needs_review`
   - delete only if the user explicitly approves deletion
3. Prefer marking and moving over deleting. PM work often needs historical traceability.
4. Keep `CURRENT_STATE.md` short and current. Move old details into logs or archive sections with links.
5. Update `MEMORY_LIFECYCLE.md` with lifecycle changes, replacements, and default-read exclusions.
6. Append the lifecycle review to `MEMORY_UPDATE_LOG.md`.

Never silently stop using a memory that affects product direction, metrics, launch criteria, compliance, risk, or a user preference. Flag it for human confirmation first.

## User Preference Setup

During initialization, offer the user the `USER_PREFERENCES.md` starter template and ask only for preferences that are relevant to the current work. Do not force a long interview.

Suggested prompt:

```markdown
To make future reviews easier to scan, I can record your PM working preferences. Quick answers are enough:

1. Preferred language and tone:
2. Review style: strict / balanced / speed-first:
3. Output length: concise / standard / detailed:
4. What should always be called out?
5. What can usually be skipped?
6. Decision style: options first / recommendation first / risks first:
7. Formatting preferences:
8. Recurring project context I should remember:
```

Treat these preferences as guidance, not current project truth. Store them in `USER_PREFERENCES.md`, not `CURRENT_STATE.md`.

## Manual Memory Update

Use this workflow when the user asks to "update memory", "refresh project-memory", "sync today's notes", "把新内容更新到项目 memory", "整理 memory", or similar. This workflow is manual and user-triggered.

1. Read `CONTEXT_MANIFEST.md`, `MEMORY_LIFECYCLE.md`, `USER_PREFERENCES.md`, `HUMAN_BRIEF.md`, `CURRENT_STATE.md`, `PENDING_UPDATES.md`, relevant `SOURCE_REGISTRY.md` rows, and only the logs relevant to the new material.
2. Identify what changed since the last memory update or handoff.
3. State a short update plan: files to edit, files intentionally left untouched, and any claims that will stay as hypotheses.
4. Route each item by status using Write Routing.
5. Promote only high-confidence, traceable evidence into `EVIDENCE_LOG.md`; keep lower-confidence material pending or hypothetical.
6. Mark processed pending items as accepted, rejected, promoted, or archived.
7. Append a concise entry to `MEMORY_UPDATE_LOG.md` with:
   - trigger/source
   - files read
   - files changed
   - facts promoted
   - evidence accepted
   - hypotheses kept open
   - pending updates resolved or left open
   - conflicts or stale items found
   - source snapshots checked
   - lifecycle changes proposed or applied
   - next recommended refresh point
8. Refresh `HUMAN_BRIEF.md` when the current goal, blocker, review load, freshness status, or next human decision changed.
9. Add `RECOVERY_NOTES.md` only when the update creates useful handoff context.

Do not describe this as automatic refresh, background sync, scheduled review, or auto-triggered audit. Say "manual update", "when invoked", or "when the user asks."

## Review Modes

Default to Standard Review unless the user explicitly asks for speed, strictness, or audit depth.

| Mode | Use when | Read depth | Output depth |
| --- | --- | --- | --- |
| Fast Review | The user says "quick scan", "spot check", "can I keep going", or wants early feedback on a draft. | Artifact plus hot-path memory; run lightweight freshness only when required by output tier. | Verdict, review load, top must-check items, and only high-risk claim rows. Keep it short. |
| Standard Review | Default for PRDs, strategy docs, data insight memos, roadmaps, and substantial revisions. | Artifact, hot-path memory, relevant pending/source rows, and relevant decisions/evidence/hypotheses. | Full PM Review Gate, claim risk scores for decision-changing or evidence-sensitive claims, conflicts, drift, and safe-to-ignore notes. |
| Audit-Grade Review | The user asks for "strict", "audit", "can this ship", "external/stakeholder-ready", or the artifact affects metrics, launch, compliance, resourcing, or a disputed decision. | Broader relevant memory, source registry rows, evidence and decision logs, previous reviews, old draft, and source excerpts when available. | Full review with scoring basis, evidence provenance, freshness caveats, unresolved questions, and a clear stop/go recommendation. |

Do not silently upgrade a brief user request into a long audit. If the risk profile suggests a deeper review, state the reason and offer or proceed with the smallest mode that can answer the user's question safely.

## PM Review Gate

Use this gate after the Agent writes or revises a PRD, strategy, data-insight memo, or long plan.

Use exactly one verdict emoji and exactly one review-load emoji at the top. The first line should let the PM understand the result without reading the tables.

Return this structure:

```markdown
## Review Verdict
🟢 Verdict: Pass · Review load: 🟢 Low
Review mode: Standard Review
One-line summary:

### Verdict Legend
- 🟢 Pass: no known ship blockers; human review can focus on optional polish or local context.
- 🟡 Needs local confirmation: usable direction, but specific claims, assumptions, or decisions need a PM check.
- 🔴 Do not ship: decision-changing risk, conflict, unsupported claim, or missing requirement must be resolved first.

## Must Check
| Priority | Location | Issue | Why it matters | Suggested action |
| --- | --- | --- | --- | --- |

## Claim Audit
| Type | Location | Claim | Evidence status | Risk score | Risk basis | Action |
| --- | --- | --- | --- | --- | --- | --- |

## Memory Conflicts
| Location | Draft says | Memory says | Source file | Resolution |
| --- | --- | --- | --- | --- |

## Drift From Previous Version
| Change type | Previous | Current | Risk |
| --- | --- | --- | --- |

## Safe To Ignore
Items reviewed but not worth human attention.
```

Claim types:

- `fact`: stated as true and should be checked.
- `metric`: number, trend, baseline, target, denominator, attribution.
- `causal`: "because", "driven by", "leads to", "therefore".
- `decision`: adopted product/strategy choice.
- `hypothesis`: plausible but unverified assumption.
- `recommendation`: proposed action.

Claim risk scoring:

Score each audited claim across five dimensions. Use 0 when no meaningful risk is visible, 1 when the claim needs confirmation, and 2 when the issue can materially change a product, metric, launch, or stakeholder decision.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Evidence gap | Clear cited evidence or user confirmation | Weak, indirect, or incomplete evidence | No evidence for a claim that sounds factual |
| Decision impact | Informational only | Could affect local wording or prioritization | Could affect scope, launch, resourcing, roadmap, or stakeholder commitment |
| Memory conflict | No conflict with relevant memory | Possible tension with `background` or incomplete memory | Conflicts with `pinned` or `active` memory |
| Metric risk | No metric or metric is well defined | Missing minor detail, such as segment or caveat | Missing denominator, time window, baseline, attribution, or definition |
| Freshness risk | Source and memory are current | Source freshness unknown or slightly stale | Source is stale, blocked, or conflicts with current input |

Risk score:

- `0-2`: low risk; usually safe to ignore or skim.
- `3-5`: medium risk; PM should confirm.
- `6-10`: high risk; include in Must Check.
- If `memory conflict = 2`, or `decision impact = 2` plus `evidence gap >= 1`, treat the claim as at least medium risk even when the total score is lower.
- In Audit-Grade Review, include the scoring basis for every non-zero dimension. In Fast Review, score only high-risk or decision-changing claims.

Risk signals:

- no evidence for a decision-changing claim
- conflicts with `pinned` or `active` project memory
- metric denominator or time window missing
- "TBD" rewritten as fact
- old constraint removed silently
- new scope or dependency introduced
- model-generated label definition changes across runs
- conclusion stronger than evidence

## Diff Review

When reviewing a revised document, first compare old vs new. Use `scripts/doc_diff_review.py` for a quick section-level diff when both drafts are plain text or Markdown.

Focus the human on:

- new claims that require evidence
- removed constraints, risks, or open questions
- softened caveats
- changed metric definitions
- changed launch criteria or success metrics
- changed label taxonomy or data inclusion rules

## Labeling Consistency Audit

Use this for repeated model labeling runs or multiple labeler outputs.

If a CSV has one row per sample and multiple label columns, run:

```bash
python3 scripts/label_consistency_audit.py input.csv --id-column id --label-columns label_run_1,label_run_2,label_run_3 --output report.md
```

If `--label-columns` is omitted, the script auto-detects columns containing `label`, `tag`, `class`, or `prediction`.

Then interpret the report for the user:

- exact agreement rate
- per-label disagreement concentration
- samples needing human review
- likely taxonomy boundary problems
- whether the label definition should be revised before more labeling

Prioritize human review for:

- samples with complete disagreement
- labels tied to core metrics or business decisions
- low-frequency but high-impact labels
- pairs of labels that frequently substitute for each other
- rows where the model rationale contradicts the label, if rationales are supplied

## Scripts

- `scripts/init_pm_memory.py`: create the `project-memory/` folder and starter files.
- `scripts/label_consistency_audit.py`: audit repeated labeling runs from CSV.
- `scripts/doc_diff_review.py`: generate a compact Markdown diff between two drafts.

## References

Read `references/project-memory-templates.md` when you need the exact file templates, review report schema, or source-design notes.

Read `references/source-attribution.md` before publishing or redistributing this skill.

## End Of Session

At a meaningful stopping point during an invoked workflow, offer to update memory if durable project state changed. This is a prompt for user confirmation, not an automatic trigger. If the user already asked to maintain or update memory in this turn, perform the manual update without extra ceremony.

Always consider:

1. Did `CURRENT_STATE.md` change?
2. Was a decision made for `DECISION_LOG.md`?
3. Was high-confidence evidence added for `EVIDENCE_LOG.md`?
4. Did an assumption belong in `HYPOTHESIS_LAB.md`?
5. Did user preference guidance change in `USER_PREFERENCES.md`?
6. Should possible changes go to `PENDING_UPDATES.md` instead of current truth?
7. Did an online source snapshot need a `SOURCE_REGISTRY.md` update?
8. Does `HUMAN_BRIEF.md` need refreshing?
9. Should `MEMORY_UPDATE_LOG.md` record this manual refresh?
10. Should `RECOVERY_NOTES.md` record the next handoff?
11. Should stale, duplicated, or superseded memory be proposed for lifecycle review?
12. Should a daily, weekly, or monthly work-review entry be offered?
