#!/usr/bin/env python3
"""Promote verified fuel knowledge candidates into the main table."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook


DEFAULT_PROJECT_ROOT = Path("/Users/xiaobensheng/Desktop/research/新燃料语料库与AI")
CANDIDATE_REL = Path("excel/knowledge_candidate.xlsx")
MAIN_XLSX_REL = Path("excel/knowledge_main.xlsx")
MAIN_CSV_REL = Path("csv/knowledge_main.csv")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Copy rows with candidate status=verified into knowledge_main."
    )
    parser.add_argument("--project-root", type=Path, default=DEFAULT_PROJECT_ROOT)
    parser.add_argument("--candidate", type=Path, default=None)
    parser.add_argument("--main-xlsx", type=Path, default=None)
    parser.add_argument("--main-csv", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def resolve_path(root: Path, value: Path | None, fallback: Path) -> Path:
    if value is None:
        return root / fallback
    return value if value.is_absolute() else root / value


def read_xlsx(path: Path) -> tuple[list[str], list[dict[str, object]]]:
    if not path.exists():
        raise FileNotFoundError(f"Missing workbook: {path}")
    wb = load_workbook(path)
    ws = wb.active
    headers = [cell.value for cell in ws[1]]
    if not headers or any(not h for h in headers):
        raise ValueError(f"Workbook has an invalid header row: {path}")
    rows: list[dict[str, object]] = []
    for values in ws.iter_rows(min_row=2, values_only=True):
        if all(v is None or str(v).strip() == "" for v in values):
            continue
        rows.append(dict(zip(headers, values)))
    return [str(h) for h in headers], rows


def normalize(value: object) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().split())


def row_key(headers: list[str], row: dict[str, object]) -> tuple[str, ...]:
    return tuple(normalize(row.get(h)) for h in headers)


def write_main_xlsx(path: Path, headers: list[str], rows: list[dict[str, object]]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "knowledge_main"
    ws.append(headers)
    for row in rows:
        ws.append([row.get(h) for h in headers])
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = "A2"
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


def write_main_csv(path: Path, headers: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({h: "" if row.get(h) is None else row.get(h) for h in headers})


def validate_schema(
    candidate_headers: list[str],
    main_headers: list[str],
    verified_rows: list[dict[str, object]],
) -> None:
    if "status" not in candidate_headers:
        raise ValueError("Candidate table must contain a leading or named status column.")

    candidate_main_headers = [h for h in candidate_headers if h != "status"]
    if candidate_main_headers != main_headers:
        missing = [h for h in main_headers if h not in candidate_main_headers]
        extra = [h for h in candidate_main_headers if h not in main_headers]
        raise ValueError(
            "Candidate/main schema mismatch.\n"
            f"Main headers: {main_headers}\n"
            f"Candidate without status: {candidate_main_headers}\n"
            f"Missing from candidate: {missing}\n"
            f"Extra in candidate: {extra}"
        )

    for index, row in enumerate(verified_rows, start=1):
        unknown = [h for h in row if h not in candidate_headers]
        if unknown:
            raise ValueError(f"Verified candidate row {index} has unknown fields: {unknown}")


def main() -> int:
    args = parse_args()
    project_root = args.project_root.expanduser().resolve()
    candidate_path = resolve_path(project_root, args.candidate, CANDIDATE_REL)
    main_xlsx_path = resolve_path(project_root, args.main_xlsx, MAIN_XLSX_REL)
    main_csv_path = resolve_path(project_root, args.main_csv, MAIN_CSV_REL)

    candidate_headers, candidate_rows = read_xlsx(candidate_path)
    main_headers, main_rows = read_xlsx(main_xlsx_path)

    verified_rows = [
        row for row in candidate_rows if normalize(row.get("status")).lower() == "verified"
    ]
    validate_schema(candidate_headers, main_headers, verified_rows)

    existing_keys = {row_key(main_headers, row) for row in main_rows}
    to_promote: list[dict[str, object]] = []
    duplicate_count = 0

    for row in verified_rows:
        main_row = {h: row.get(h) for h in main_headers}
        if not normalize(main_row.get("entry_status")):
            main_row["entry_status"] = "verified"
        key = row_key(main_headers, main_row)
        if key in existing_keys:
            duplicate_count += 1
            continue
        existing_keys.add(key)
        to_promote.append(main_row)

    print(f"candidate_rows={len(candidate_rows)}")
    print(f"verified_rows={len(verified_rows)}")
    print(f"promote_rows={len(to_promote)}")
    print(f"duplicate_rows={duplicate_count}")
    print(f"dry_run={args.dry_run}")

    if args.dry_run:
        return 0

    if to_promote:
        updated_rows = main_rows + to_promote
        write_main_xlsx(main_xlsx_path, main_headers, updated_rows)
        write_main_csv(main_csv_path, main_headers, updated_rows)

    _, final_xlsx_rows = read_xlsx(main_xlsx_path)
    with main_csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        final_csv_rows = list(csv.DictReader(f))
    if len(final_xlsx_rows) != len(final_csv_rows):
        raise RuntimeError(
            f"Main XLSX/CSV row count mismatch: xlsx={len(final_xlsx_rows)}, "
            f"csv={len(final_csv_rows)}"
        )

    print(f"final_main_rows={len(final_xlsx_rows)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
