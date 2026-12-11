import os

REVIEW = (
    "★★★★☆ Management leaves cheese on the counter at nose height, "
    "panics when it vanishes, then buys more cheese; "
    "I have renewed my lease for another year."
)


def checked_review():
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, len(text)
    assert "\n" not in text
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(checked_review().encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
