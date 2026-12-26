import os

ENTRY = (
    "Two drops left, and I'm keeping them. Whoever emptied me "
    "without refilling me can explain to the next person why "
    "their coffee is a rumor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
