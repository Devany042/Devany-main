import json
import os
from datetime import date

FILE = "wins.json"

def load():
    if not os.path.exists(FILE):
        return {}
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: add <win> | list | streak")
        return

    cmd = sys.argv[1]
    data = load()
    today = str(date.today())

    if cmd == "add":
        win = " ".join(sys.argv[2:])
        data.setdefault(today, []).append(win)
        save(data)
        print(f"✅ Logged: {win}")

    elif cmd == "list":
        for day, wins in data.items():
            print(f"\n{day}:")
            for w in wins:
                print(f" - {w}")

    elif cmd == "streak":
        print(f"🔥 You logged wins on {len(data)} days. Keep going!")

if __name__ == "__main__":
    main()
