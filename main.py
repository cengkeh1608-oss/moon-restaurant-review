import os

ENTRY = (
    "Four stars: the bread arrives dusted with regolith, the glasses ring "
    "through ten-minute moonquakes, and Earth hangs over the table like it "
    "is waiting for a tip."
)


def check(entry):
    # Gate: UTF-8 text of 1..240 characters, not only whitespace, one sentence.
    assert 1 <= len(entry) <= 240, "entry must be 1..240 characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry.count(".") == 1 and entry.endswith("."), "entry must be one sentence"
    lowered = entry.lower()
    for word in ("moonquakes", "regolith", "earth", "stars"):
        assert word in lowered, f"entry must mention {word}"


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
