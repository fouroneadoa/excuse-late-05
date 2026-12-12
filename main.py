import os

ENTRY = (
    "Sorry I'm late. I tipped a living statue $2; he followed me "
    "6 blocks to thank me and is still posing outside."
)


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 120:
        raise ValueError("entry exceeds the 120 character gate")
    text.encode("utf-8")
    return text


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
