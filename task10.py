import json
from task03 import load_text_records

records = load_text_records()
# JSON keeps the records on disk so they can be loaded after the program exits.
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)

with open("records.json", encoding="utf-8") as file:
    restored = json.load(file)

for record in restored:
    print(record)
print("Restored records:", len(restored))
print("Total:", sum(record["value"] for record in restored))
