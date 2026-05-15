---
name: update-fuel-knowledge
description: Maintain the maritime alternative fuel knowledge corpus by generating, reviewing, and promoting structured candidate entries. Use when updating the fuel knowledge base, extracting candidate entries from Zotero or PDFs, reviewing knowledge_candidate.xlsx, moving verified rows into knowledge_main, or deciding how to fill fuel_type, pathway, source_* or status fields.
---

# Update Fuel Knowledge

## Purpose

Use this skill to maintain the maritime alternative fuel knowledge corpus as a curated knowledge table, not as a loose literature excerpt archive.

The goal is to help an agent generate and review candidate entries for:

`/Users/xiaobensheng/Desktop/research/新燃料语料库与AI`

## Core Rules

- Do not write AI-generated rows directly into `knowledge_main`.
- Write generated rows to `excel/knowledge_candidate.xlsx` first.
- Only human-confirmed `status=verified` rows are suitable for `knowledge_main`.
- Treat `pathway` as the fuel production pathway only. Do not put ICE, fuel cell, ship type, or engine technology there.
- Prefer Zotero metadata for `source_title`, `source_time`, and `source_url`.
- `source_quote` must come from the source text, not from model paraphrase.

## Default Workflow

1. Inspect the project files and current table schemas.
2. Prefer Zotero mode when the source exists in Zotero.
3. Generate candidate rows into `knowledge_candidate.xlsx`.
4. Review candidate rows for scope, source, pathway, value, and boundary problems.
5. Only after human approval, help move verified rows into `knowledge_main` if requested.

Recommended Zotero command:

```bash
cd /Users/xiaobensheng/Desktop/research/新燃料语料库与AI
python3 scripts/generate_candidates.py --input zotero --zotero-query "<query>" --provider deepseek
```

Specific Zotero item:

```bash
python3 scripts/generate_candidates.py --input zotero --zotero-item-key <ZOTERO_ITEM_KEY> --provider deepseek
```

PDF fallback:

```bash
python3 scripts/generate_candidates.py --input pdf --provider deepseek
```

## Detailed Rules

Read [references/fuel-knowledge-workflow.md](references/fuel-knowledge-workflow.md) before changing schemas, reviewing candidates, or promoting rows into the main table.
