# Fuel Knowledge Skills

Codex skills for maintaining the maritime alternative fuel knowledge corpus.

Project corpus path:

```text
/Users/xiaobensheng/Desktop/research/新燃料语料库与AI
```

## Skills

### update-fuel-knowledge

Generate and review candidate knowledge rows from Zotero items or PDFs.

Use it when:

- extracting structured candidate entries into `excel/knowledge_candidate.xlsx`
- deciding how to fill `fuel_type`, `feedstock`, `pathway`, `source_*`, `confidence`, or candidate `status`
- reviewing candidate rows before human confirmation

Key rule: generated rows stay in the candidate table first. Agents must not directly write generated rows into `knowledge_main`.

### promote-fuel-knowledge

Promote human-verified candidate rows into the main knowledge table.

Use it when:

- candidate rows in `knowledge_candidate.xlsx` have `status=verified`
- those rows should be copied into `excel/knowledge_main.xlsx` and `csv/knowledge_main.csv`
- fields need to be matched safely by header name

Default dry run:

```bash
python3 ~/.codex/skills/promote-fuel-knowledge/scripts/promote_verified.py --dry-run
```

Execute promotion:

```bash
python3 ~/.codex/skills/promote-fuel-knowledge/scripts/promote_verified.py
```

## Review Status Convention

Candidate rows use `status=verified` for human-reviewed entries that can be promoted to the main table.

Generated rows should remain `draft` or `needs_check_*` until reviewed.

## Repository Layout

```text
README.md
update-fuel-knowledge/
  SKILL.md
  agents/openai.yaml
  references/fuel-knowledge-workflow.md
promote-fuel-knowledge/
  SKILL.md
  agents/openai.yaml
  scripts/promote_verified.py
```
