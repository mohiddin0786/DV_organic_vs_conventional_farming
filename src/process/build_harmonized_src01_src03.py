import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INTERIM = ROOT / "data" / "interim"
OUTPUT = ROOT / "data" / "processed" / "harmonized.csv"

SYSTEM_MAP = {
    "BIODYN": ("BIODYN", "organic"),
    "BIOORG": ("BIOORG", "organic"),
    "CON": ("CON", "conventional"),
    "CONBtC": ("CONBT", "conventional"),
    "CONBT": ("CONBT", "conventional"),
}

FIELDS = [
    "source",
    "crop",
    "period",
    "depth",
    "system",
    "system_group",
    "metric",
    "value",
    "unit",
    "spread",
    "spread_type",
    "note",
]


def load_csv(name):
    with (INTERIM / name).open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def crop_note(crop, period):
    if crop == "wheat2":
        note = "extra wheat on CONBT only; already included in total_rotation; label separately"
        if period.startswith("average"):
            note += "; average includes years without wheat2"
        return note
    if crop == "total_rotation":
        return "rotation total; exclude from individual-crop comparisons"
    return ""


def add_rows(rows, source_name, csv_name, metric, value_field="value", unit_field="unit"):
    for record in load_csv(csv_name):
        original_crop = record["crop"]
        if original_crop == "seed_cotton":
            crop = "cotton"
        else:
            crop = original_crop

        system, system_group = SYSTEM_MAP[record["system"]]
        spread = record.get("spread", "")
        rows.append({
            "source": source_name,
            "crop": crop,
            "period": record["period"],
            "depth": "",
            "system": system,
            "system_group": system_group,
            "metric": metric,
            "value": record[value_field],
            "unit": record[unit_field],
            "spread": spread,
            "spread_type": record.get("spread_type", ""),
            "note": crop_note(crop, record["period"]),
        })


def main():
    rows = []

    add_rows(
        rows,
        "SRC01",
        "SRC01_table3_yield.csv",
        "yield",
    )
    add_rows(
        rows,
        "SRC01",
        "SRC01_table4_gross_margin.csv",
        "gross_margin",
    )

    for record in load_csv("SRC01_cost_tables_long.csv"):
        if record["cost_category"] != "total":
            continue
        system, system_group = SYSTEM_MAP[record["system"]]
        rows.append({
            "source": "SRC01",
            "crop": record["crop"],
            "period": record["period"],
            "depth": "",
            "system": system,
            "system_group": system_group,
            "metric": "cost_total",
            "value": record["value"],
            "unit": record["unit"],
            "spread": "",
            "spread_type": "",
            "note": "",
        })

    for record in load_csv("SRC03_soil_values.csv"):
        if record["metric"] not in ("soc_stock", "bulk_density"):
            continue
        if record["system"] not in SYSTEM_MAP:
            continue
        system, system_group = SYSTEM_MAP[record["system"]]
        rows.append({
            "source": "SRC03",
            "crop": "",
            "period": record["period"],
            "depth": record["depth"],
            "system": system,
            "system_group": system_group,
            "metric": record["metric"],
            "value": record["value"],
            "unit": record["unit"],
            "spread": record["spread"],
            "spread_type": record["spread_type"] if "spread_type" in record else "",
            "note": "",
        })

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    keys = [
        (
            row["source"],
            row["crop"],
            row["period"],
            row["depth"],
            row["system"],
            row["metric"],
        )
        for row in rows
    ]
    if len(keys) != len(set(keys)):
        raise RuntimeError("Duplicate harmonized rows found")

    required_source_counts = {
        "SRC01": sum(row["source"] == "SRC01" for row in rows),
        "SRC03": sum(row["source"] == "SRC03" for row in rows),
    }
    if not all(required_source_counts.values()):
        raise RuntimeError("Expected SRC01 and SRC03 rows not found")

    expected_metric_counts = {
        "yield": 50,
        "gross_margin": 50,
        "cost_total": 12,
        "soc_stock": 4,
        "bulk_density": 4,
    }
    metric_counts = {
        metric: sum(row["metric"] == metric for row in rows)
        for metric in expected_metric_counts
    }
    if metric_counts != expected_metric_counts:
        raise RuntimeError(
            f"Metric counts differ from interim sources: "
            f"expected {expected_metric_counts}, got {metric_counts}"
        )

    wheat2_rows = [row for row in rows if row["crop"] == "wheat2"]
    rotation_rows = [row for row in rows if row["crop"] == "total_rotation"]
    if not wheat2_rows or not rotation_rows:
        raise RuntimeError("wheat2 or total_rotation rows missing")
    required_wheat2_note = "extra wheat on CONBT only; already included in total_rotation; label separately"
    if any(required_wheat2_note not in row["note"] for row in wheat2_rows):
        raise RuntimeError("wheat2 rows are not flagged")
    if any("rotation total" not in row["note"] for row in rotation_rows):
        raise RuntimeError("total_rotation rows are not flagged")

    print("wrote", OUTPUT.relative_to(ROOT), len(rows), "rows")
    print("source counts:", required_source_counts)
    print("metric counts:", metric_counts)
    print("checked source row counts and unique row keys; no values altered")


if __name__ == "__main__":
    main()
