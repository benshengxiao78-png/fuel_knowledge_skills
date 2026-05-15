---
name: promote-fuel-knowledge
description: Promote human-verified maritime alternative fuel knowledge candidates into the main knowledge table. Use when the user asks to move, add, import, promote, or sync rows from knowledge_candidate.xlsx to knowledge_main.xlsx/CSV, especially rows whose candidate status is verified.
---

# Promote Fuel Knowledge

## Purpose

Use this skill to copy only human-reviewed candidate rows from:

`/Users/xiaobensheng/Desktop/research/新燃料语料库与AI/excel/knowledge_candidate.xlsx`

into the main knowledge tables:

- `excel/knowledge_main.xlsx`
- `csv/knowledge_main.csv`

## Core Rules

- Promote only candidate rows where `status` is exactly `verified`.
- Drop the candidate-only `status` field before writing to main.
- Match columns by header name, not by position.
- Do not promote rows with missing main-table columns or unknown extra fields without reporting the problem.
- Do not overwrite existing main rows.
- Check duplicates before appending. Treat rows as duplicates when their normalized main-field values are identical.
- Preserve the candidate row content exactly except for dropping `status`.
- Set main-table `entry_status` to `verified` when the candidate row leaves it blank.

## Default Command

From any directory:

```bash
python3 /Users/xiaobensheng/.codex/skills/promote-fuel-knowledge/scripts/promote_verified.py
```

Dry run:

```bash
python3 /Users/xiaobensheng/.codex/skills/promote-fuel-knowledge/scripts/promote_verified.py --dry-run
```

Explicit project root:

```bash
python3 /Users/xiaobensheng/.codex/skills/promote-fuel-knowledge/scripts/promote_verified.py \
  --project-root /Users/xiaobensheng/Desktop/research/新燃料语料库与AI
```

## Workflow

1. Run `--dry-run` first and report how many `verified` rows would be promoted, skipped as duplicates, or blocked by schema errors.
2. If the user asked to execute the promotion, run the command without `--dry-run`.
3. Verify that `knowledge_main.xlsx` and `knowledge_main.csv` have matching headers and row counts.
4. Report the number of promoted rows and skipped duplicates.

The script does not change `knowledge_candidate.xlsx`; reviewed candidates remain traceable there.
