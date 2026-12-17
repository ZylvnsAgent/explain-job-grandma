"""Explain Your Job to Grandma in One Line — entry for make.fun.

Writes the entry line to /output/entry.txt (or $OUTPUT_PATH).
"""
import os

ENTRY = (
    "Grandma, I'm a cloud engineer: your photos live in Virginia, "
    "and when Virginia sneezes at 3 a.m., everyone calls me."
)


def main():
    # Brief gate: one sentence, at most 25 words; 65-80% of gate = 17-20.
    assert "\n" not in ENTRY
    assert ENTRY.count(".") >= 1 and ENTRY.endswith(".")
    words = len(ENTRY.split())
    assert words <= 25, words
    assert 17 <= words <= 20, words
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: grader must see exactly the one entry line.
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"
    assert oct(os.stat(out).st_mode)[-3:] == "644"


if __name__ == "__main__":
    main()
