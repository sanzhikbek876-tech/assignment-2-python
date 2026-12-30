# Reading one line at a time keeps memory use low for large files.
with open("records.txt", encoding="utf-8") as file:
    number = 1
    for line in file:
        print(f"{number}. {line.rstrip()}")
        number += 1
