import os

TEXT = (
    "I rang at 7 - three times - but you slapped snooze like a man "
    "defusing a bomb, so I assumed we were both quitting today."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
