from task03 import load_text_records

records = load_text_records()
values = [record["value"] for record in records]
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Online store orders (KZT)\n")
    file.write(f"Records: {len(records)}\n")
    file.write(f"Total: {sum(values)} KZT\n")
    file.write(f"Minimum: {min(values)} KZT\n")
    file.write(f"Maximum: {max(values)} KZT\n")

with open("summary.txt", encoding="utf-8") as file:
    print(file.read().rstrip())
