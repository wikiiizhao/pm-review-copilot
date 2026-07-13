# Changelog

## Unreleased

- Added the Chinese-only `pm-review-copilot-lite` skill as an independent low-token option alongside the existing full English and Chinese skills.
- Added progressive workflow loading, sparse non-empty review reports, deterministic memory freshness checks, compact full-change diff output, and lazy project-memory initialization to the Lite version.
- Updated Chinese, English, Japanese, and Korean documentation so users can choose and install the full or Lite workflow independently.

## 0.3.0 - Workflow Routing & Review Scoring - 2026-07-07

- Added scenario routing tables to the Chinese and English skills so intent maps directly to workflow, first-read files, writable files, freshness requirements, and output format.
- Added three review modes: Fast Review, Standard Review, and Audit-Grade Review.
- Added five-dimension claim risk scoring for evidence gaps, decision impact, memory conflicts, metric risk, and freshness risk.
- Updated review templates in the reference docs and initialization scripts to include claim risk scores and scoring basis.
- Added freshness checks before important PM outputs, including explicit trigger tiers and stale-source handling.
- Added `PENDING_UPDATES.md` and `SOURCE_REGISTRY.md` to separate unconfirmed changes from durable project facts and to track online-document snapshots.
- Added high-confidence-only evidence guidance, including evidence provenance and saved conversation excerpts under `evidence-sources/`.
- Added `work-memory/` for daily, weekly, and monthly work reviews without polluting project memory.
- Updated Chinese and English README documentation to explain routing, review modes, risk scoring, memory freshness, source snapshots, evidence provenance, and work-review workflows.

## 0.1.0

- Added English skill `pm-review-copilot`.
- Added Chinese skill `pm-review-copilot-zh`.
- Added visual Review Verdict format with 🟢🟡🔴 status.
- Added manual memory update workflow and `MEMORY_UPDATE_LOG.md`.
- Added `USER_PREFERENCES.md` for PM working style and output preferences.
- Added Chinese outputs for initialization, diff review, and labeling audit scripts.
- Added multilingual GitHub documentation in Chinese, English, Japanese, and Korean.
