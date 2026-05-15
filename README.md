# Fuel Knowledge Skills

Codex skills for maintaining a maritime alternative fuel knowledge corpus.

This repository contains two workflow skills:

- `update-fuel-knowledge`: generate and review candidate knowledge rows from Zotero items or PDFs.
- `promote-fuel-knowledge`: move human-verified candidate rows into the main knowledge table.

## Skills

### `update-fuel-knowledge`

Use this skill to update `knowledge_candidate.xlsx`.

It helps agents:

- extract structured candidate entries from Zotero or PDF sources
- fill `fuel_type`, `feedstock`, `pathway`, `source_*`, `confidence`, and candidate `status`
- keep generated rows in the candidate table until human review

Generated rows should remain `draft` or `needs_check_*`. Agents should not mark rows as `verified`.

### `promote-fuel-knowledge`

Use this skill to promote reviewed candidates into the main knowledge table.

It promotes only rows where:

```text
status=verified
```

The bundled script matches fields by header name, drops the candidate-only `status` field, updates the Excel and CSV main tables, and skips duplicate rows.

Dry run from the skill directory:

```bash
python3 scripts/promote_verified.py --dry-run
```

Execute from the skill directory:

```bash
python3 scripts/promote_verified.py
```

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

## Status Convention

Candidate rows use these review states:

- `draft`: extracted but not reviewed
- `needs_check_*`: useful but requires targeted review
- `verified`: human-reviewed and ready for promotion
