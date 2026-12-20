import os

LINE = "2 AM: you ate Priya's labelled lasagna with your fingers, blamed the cat. I kept your fingerprints in the butter. The cat has an alibi."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
