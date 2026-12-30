import json
from task07 import collect_record


def load_records():
    """Restore the saved list or start an empty one on the first run."""
    try:
        with open("records.json", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(records):
    """Save the complete list as UTF-8 JSON."""
    with open("records.json", "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)


def calculate_summary(records):
    """Compute statistics only when at least one record exists."""
    if not records:
        return None
    values = [record["value"] for record in records]
    return {
        "Count": len(values), "Total": sum(values),
        "Minimum": min(values), "Maximum": max(values),
        "Average": sum(values) / len(values),
    }


def display_summary(summary):
    """Print the statistics or the empty-list message."""
    if summary is None:
        print("No records available")
        return
    for label, value in summary.items():
        print(f"{label}: {value}")


def main():
    """Load, optionally add and save one record, then show the summary."""
    records = load_records()
    record = collect_record()
    if record is not None:
        records.append(record)
        save_records(records)
    else:
        print("Cancelled.")
    display_summary(calculate_summary(records))


if __name__ == "__main__":
    main()
