from task06 import append_record


def read_value():
    """Read a nonnegative integer or return None on cancellation."""
    while True:
        entry = input("Value (q to cancel): ").strip()
        if entry.casefold() == "q":
            return None
        try:
            value = int(entry)
        except ValueError:
            print("Enter a whole number.")
            continue
        if value < 0:
            print("The value cannot be negative.")
            continue
        return value


def collect_record():
    """Collect the five fields, stopping immediately if cancelled."""
    value = read_value()
    if value is None:
        return None
    return {
        "name": input("Name: ").strip(),
        "category": input("Category: ").strip(),
        "status": input("Status: ").strip(),
        "value": value,
        "code": input("Code: ").strip(),
    }


if __name__ == "__main__":
    record = collect_record()
    if record is None:
        print("Cancelled.")
    else:
        append_record(record)
