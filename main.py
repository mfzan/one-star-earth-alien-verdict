"""One-star review of planet Earth, filed by a disappointed alien tourist.

Writes the review to entry.txt inside the output directory (the
MAKEFUN_OUTPUT_DIR environment variable when set, /output otherwise).
The text is fixed: two sentences, one specific grievance, one verdict.
No network, no clock, no randomness, so every run writes the same bytes.
Only the entry file itself is made world-readable (mode 0644); the
output directory is never chmodded, since the grader owns it.
"""

import os

# The review: the planet's own star is treated as a faulty hotel amenity
# that switches off every evening with no warning, no refund and no
# explanation from staff, and the verdict is a flat one star. The verdict
# joins the star rating with a semicolon so the whole review stays at
# exactly two sentences: grievance first, verdict second.
REVIEW = (
    "Booked a week on Earth and the local star switches itself off "
    "every evening without warning, without a refund, and without a "
    "single member of staff able to explain why. "
    "One star; I will not be reincarnating here."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
