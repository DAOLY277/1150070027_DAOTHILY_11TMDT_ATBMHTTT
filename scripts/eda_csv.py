import csv
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "test_cases.csv"
REPORT_PATH = ROOT / "reports" / "csv_eda.txt"

def main():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV has no header.")

        headers = [h.strip().lower() for h in reader.fieldnames]
        rows = [
            {
                (k or "").strip().lower(): (v or "").strip()
                for k, v in row.items()
            }
            for row in reader
        ]

    required = {
        "test_id", "category", "input",
        "expected_vulnerable", "expected_secure"
    }
    missing = required - set(headers)
    if missing:
        raise ValueError(
            f"Missing columns: {', '.join(sorted(missing))}. "
            f"Actual columns: {headers}"
        )

    categories = Counter(r["category"] or "(blank)" for r in rows)
    lengths = [len(r["input"]) for r in rows]
    blank_counts = {
        col: sum(not r.get(col, "") for r in rows)
        for col in sorted(required)
    }

    lines = [
        "DT066 SECURITY PROJECT - CSV EDA",
        "=" * 38,
        f"Dataset: {CSV_PATH.relative_to(ROOT)}",
        f"Total test cases: {len(rows)}",
        "",
        "Test cases by category:"
    ]

    for category, count in sorted(categories.items()):
        lines.append(f"  {category}: {count}")

    lines += [
        "",
        "Input length:",
        f"  Minimum: {min(lengths) if lengths else 0}",
        f"  Maximum: {max(lengths) if lengths else 0}",
        f"  Average: {mean(lengths):.2f}" if lengths else "  Average: 0",
        "",
        "Blank required fields:"
    ]

    for col, count in blank_counts.items():
        lines.append(f"  {col}: {count}")

    for col, title in [
        ("expected_vulnerable", "Expected results - vulnerable"),
        ("expected_secure", "Expected results - secure")
    ]:
        lines += ["", title + ":"]
        for value, count in sorted(
            Counter(r[col] or "(blank)" for r in rows).items()
        ):
            lines.append(f"  {value}: {count}")

    lines += [
        "",
        "Note: Dataset statistics only; not actual test pass rates."
    ]

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nSaved report: {REPORT_PATH}")

if __name__ == "__main__":
    main()
