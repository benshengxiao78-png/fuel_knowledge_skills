# Fuel Knowledge Workflow

## Project Paths

Project root:

`/Users/xiaobensheng/Desktop/research/新燃料语料库与AI`

Important files:

- Main table: `excel/knowledge_main.xlsx`
- Main CSV: `csv/knowledge_main.csv`
- Candidate table: `excel/knowledge_candidate.xlsx`
- Candidate generator: `scripts/generate_candidates.py`
- Project notes: `md/语料库说明.md`

The skill should reference the project script in place. Do not copy it into the skill folder.

## Table Purpose

The corpus is a structured knowledge base for judging maritime alternative fuel applicability. It is not a general literature excerpt store.

A row is acceptable only if it can support a concrete judgment about a fuel, feedstock, production pathway, indicator, boundary, scope, source, or quoted evidence.

Avoid adding rows that only say a fuel is promising, important, or broadly sustainable without a concrete field, scope, value, condition, or source quote.

## Main Schema

`knowledge_main` fields:

```text
fuel_type,feedstock,pathway,information_type,indicator,value,unit,comparison_baseline,method_boundary,geographic_scope,temporal_scope,applicable_scope,claim,source_title,source_time,source_url,source_location,source_quote,confidence,entry_status,notes
```

`knowledge_candidate` has the same fields plus leading `status`.

## Field Rules

- `fuel_type`: use the most specific fuel available, such as FAME, HVO, bio-methanol, bio-LNG, LNG, blue ammonia, green ammonia.
- `feedstock`: raw material or upstream source, such as used cooking oil, forest residue, biomass, natural gas, renewable electricity.
- `pathway`: fuel production pathway only, such as transesterification, HEFA, hydrotreating, gasification-FT, anaerobic digestion, fermentation, electrolysis, or steam methane reforming with CCS.
- Do not put ICE, fuel cell, dual-fuel engine, ship type, or onboard machinery in `pathway`; place that context in `applicable_scope`.
- `information_type`: use a compact category such as lifecycle_GHG, fuel_property, cost_information, availability_scalability, engine_compatibility, storage_requirement, bunkering_information, regulatory_requirement, sustainability_criterion, technology_readiness, or case_study.
- `indicator`: specific measurable or judgeable item, such as lifecycle GHG reduction, carbon intensity, sulfur content, MFSP, carbon price required, or TRL.
- `value` and `unit`: fill both when a numeric value exists. Leave both blank if the row is purely qualitative.
- `comparison_baseline`: comparison target, such as HFO, MGO, VLSFO, fossil diesel, or 2010 baseline.
- `method_boundary`: method or boundary, such as WtW, WtT, TtW, well-to-propeller, LCA, TEA, GWP100.
- `geographic_scope`: EU, US, California, global, or another source-defined region.
- `temporal_scope`: time period that the claim/value applies to, such as 2030, 2040, near-term, long-term, or a scenario year. Do not use it for publication date.
- `applicable_scope`: operational, regulatory, ship, route, engine, or scenario context.
- `claim`: concise agent-written sentence summarizing the row.
- `source_title`: title of the article, report, regulation, or database entry.
- `source_time`: publication or release date in `YYYY-MM-DD` when available.
- `source_url`: DOI URL, publisher URL, report URL, database URL, or official source URL.
- `source_location`: exact place inside the source, such as page, table, figure, section, article, or annex.
- `source_quote`: short exact quote from the source text supporting the row.
- `confidence`: high, medium, or low.
- `entry_status`: draft, needs_check, or verified for main-table compatibility.
- `notes`: boundary limitations, source caveats, data assumptions, or review comments.

## Source Rules

Prefer Zotero mode when possible. Zotero should supply `source_title`, `source_time`, and `source_url` when the metadata exists. The model should not guess those fields from journal names, page headers, or publisher boilerplate.

`source_quote` must still come from the source text. A row without a usable `source_quote` is not verified.

If Zotero and PDF disagree on date/title/URL, mark the candidate with a source-related `status` and explain the conflict in `notes`.

## Status Rules

Candidate `status` values:

- `draft`: AI-generated and not reviewed.
- `needs_check_scope`: application scope, ship type, region, scenario, or regulatory coverage is unclear.
- `needs_check_value`: numeric value, unit, percentage, economic value, or conversion needs review.
- `needs_check_boundary`: WtW/WtT/TtW, LCA/TEA, GWP100, or other method boundary is unclear.
- `needs_check_source`: title, URL, source location, or source quote is confused or incomplete.
- `needs_check_source_time`: publication or release date is questionable, conflicting, or wrongly normalized.
- `needs_check_fuel_or_pathway`: fuel type, feedstock, or production pathway is unclear, especially if onboard technology was placed in `pathway`.
- `verified`: human-reviewed and suitable for main-table promotion.

Agents must not automatically mark generated rows as `verified`.

## Candidate Generation

Default Zotero query mode:

```bash
cd /Users/xiaobensheng/Desktop/research/新燃料语料库与AI
python3 scripts/generate_candidates.py --input zotero --zotero-query "<query>" --provider deepseek
```

Specific item:

```bash
python3 scripts/generate_candidates.py --input zotero --zotero-item-key <ZOTERO_ITEM_KEY> --provider deepseek
```

PDF fallback:

```bash
python3 scripts/generate_candidates.py --input pdf --provider deepseek
```

If the user has not configured a provider key, explain how to configure the relevant environment variable without asking them to share the key.

## Reviewing Candidates

When reviewing `knowledge_candidate.xlsx`:

1. Check whether each row supports a concrete applicability judgment.
2. Check `pathway` for engine/ship terms and move those to `applicable_scope` if needed.
3. Check that `source_title`, `source_url`, and `source_time` are metadata, not page headers or journal issue text.
4. Check `source_location` points to where the quote came from.
5. Check `source_quote` is exact and sufficient.
6. Check numeric values have units and boundaries.
7. Leave uncertain rows in `draft` or `needs_check_*`.
8. Mark `verified` only after human confirmation.

## Promoting to Main

Only promote rows after the user explicitly asks or confirms. Promotion means copying verified rows into `knowledge_main` while dropping the candidate-only `status` field.

Do not overwrite existing main-table rows without checking for duplicates or conflicts. Compare at least fuel_type, feedstock, pathway, information_type, indicator, method_boundary, geographic_scope, temporal_scope, source_title, and source_quote.
