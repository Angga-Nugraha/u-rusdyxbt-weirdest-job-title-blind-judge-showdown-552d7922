"""Write the entry for Weirdest Job Title: Blind Judge Showdown.

Stdlib only. Writes the chosen job title to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), exactly as the judge will read it.
"""

import os

TITLE = "Senior Vice President of Awkward Silences"


def main():
    # Self-check against the competition gate: 1 to 60 characters,
    # UTF-8 text, not only white space. Refuse to write an invalid entry.
    assert 1 <= len(TITLE) <= 60, f"title is {len(TITLE)} chars, gate allows 1-60"
    assert TITLE.strip(), "title must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TITLE)


if __name__ == "__main__":
    main()
