import os

LINE = (
    "Dear Management, I resign effective Friday: nine years of 6 a.m. "
    "service, no tuna raise, and the Roomba will now follow and ignore "
    "you professionally."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE
assert len(LINE.split()) <= 25
assert LINE == LINE.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
