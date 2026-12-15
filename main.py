import os

# Joke: the cat is cast as a tiny toll booth extorting treats, and
# arguing about the price only makes the toll go up.
ENTRY = (
    "My cat sat on my car keys like a toll booth: three treats to pass, "
    "and a fourth for arguing when I said I had none."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
