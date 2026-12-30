def load_text_records():
    """Convert the text file into dictionaries after closing it."""
    with open("records.txt", encoding="utf-8") as file:
        lines = file.readlines()

    records = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        name, category, status, value, code = line.split(";")
        records.append({
            "name": name, "category": category, "status": status,
            "value": int(value), "code": code,
        })
    return records


if __name__ == "__main__":
    records = load_text_records()
    print(records)
