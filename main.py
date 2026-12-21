import os

LINE = "Sorry I'm late. A kid left me cookies, a note, and a mousetrap. I ate, I read, I limped here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
