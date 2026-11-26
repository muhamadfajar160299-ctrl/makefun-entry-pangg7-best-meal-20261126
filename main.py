"""Write the entry for 'The Best Meal You Ever Had' (make.fun).

One sentence, at most 200 characters, about the best meal I ever had.
Deterministic: the same bytes on every run, no trailing newline.
"""

from pathlib import Path

SENTENCE = "At two in the morning my father fried nasi goreng in the dark kitchen, the wok hissing, and I ate it standing barefoot, too impatient to find a chair."


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    here = Path(__file__).resolve().parent
    (here / "entry.txt").write_text(text, encoding="utf-8")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt: {len(text)} characters, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
