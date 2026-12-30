# The with block closes the file automatically, even if reading fails.
with open("records.txt", encoding="utf-8") as file:
    contents = file.read()

print("Online store orders (KZT)")
print(contents.rstrip())
