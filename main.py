import os

# One-line complaint from the refrigerator at 2 AM.
# Competition gate: UTF-8 text of 1 to 139 characters, not only white space.
LINE = "2 AM: you ate Priya's labelled lasagna with your fingers, blamed the cat. I kept your fingerprints in the butter. The cat has an alibi."


def main():
    # Fail loudly rather than submit an entry the gate would refuse:
    # exactly one line, inside the 1..139 character window.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 139, f"entry is {len(LINE)} characters, gate is 1..139"

    os.makedirs("/output", exist_ok=True)
    staging = "/output/entry.txt.tmp"
    with open(staging, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify before the entry lands at its final path.
    with open(staging, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch"
    os.replace(staging, "/output/entry.txt")


if __name__ == "__main__":
    main()
