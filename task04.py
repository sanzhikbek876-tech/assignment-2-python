term = input("Search by name, category or other field: ").strip().casefold()
if not term:
    print("Please enter a nonempty search term.")
else:
    found = False
    with open("records.txt", encoding="utf-8") as file:
        for line in file:
            if term in line.casefold():
                print(line.strip())
                found = True
    if not found:
        print("No matching records")
