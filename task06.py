from pathlib import Path


def append_record(record):
    """Append one complete line, including after an unterminated line."""
    path = Path("records.txt")
    previous = path.read_bytes() if path.exists() else b""
    separator = "\n" if previous and not previous.endswith(b"\n") else ""
    with path.open("a", encoding="utf-8") as file:
        # Mode "w" would truncate the file and erase earlier records.
        file.write(separator + ";".join(map(str, record.values())) + "\n")
    print(path.read_text(encoding="utf-8").rstrip())


if __name__ == "__main__":
    new_record = {}
    for field in ("name", "category", "status", "value", "code"):
        new_record[field] = input(f"{field}: ").strip()
    append_record(new_record)
