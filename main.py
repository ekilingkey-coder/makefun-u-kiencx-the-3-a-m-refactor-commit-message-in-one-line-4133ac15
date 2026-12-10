import os

LINE = "Rewrote the seed data so every user has a favorite color — production now has 40,000 users who all agree on blue."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()