import os
# Output is written only to the directory from MAKEFUN_OUTPUT_DIR.

SENTENCE = (
    "At two in the morning my father fried nasi goreng in the dark "
    "kitchen, the wok hissing, and I ate it standing barefoot, too "
    "impatient to find a chair."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
