import json


def greet_user():
    """Save a new user's name or greet a returning user."""
    try:
        with open("username.json", encoding="utf-8") as file:
            name = json.load(file)
    except FileNotFoundError:
        name = input("Your name: ").strip()
        while not name:
            name = input("Please enter a name: ").strip()
        with open("username.json", "w", encoding="utf-8") as file:
            json.dump(name, file, ensure_ascii=False)
        print(f"Welcome, {name}! Your name has been saved.")
    else:
        print(f"Welcome back, {name}!")


if __name__ == "__main__":
    greet_user()
