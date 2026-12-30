def show_file_summary(filename):
    """Count nonempty lines and whitespace-separated words."""
    try:
        with open(filename, encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Missing file: {filename}")
    else:
        lines = sum(bool(line.strip()) for line in text.splitlines())
        words = len(text.split())
        print(f"{filename}: {lines} nonempty lines, about {words} words")


if __name__ == "__main__":
    for filename in ("records.txt", "missing.txt", "notes.txt"):
        show_file_summary(filename)
