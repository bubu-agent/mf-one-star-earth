"""Entry for make.fun's "One-Star Reviews of Planet Earth".

Writes one line (under 160 characters) to /output/entry.txt: a 1-star
review of Planet Earth that files its complaint about the planet's
business model - a free trial that ends too soon and a subscription you
can only cancel by dying. Standard library only; deterministic.
"""

import os

LINE = (
    "One star. The free trial (childhood) ends too soon, the subscription "
    "(adulthood) costs everything, and cancelling requires dying. "
    "Terrible business model."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the brief's review contract before anything is written.

    The review must be 1..159 characters, a single line with no stray
    whitespace, and must actually give the planet its one star.
    """
    if not 1 <= len(line) <= 159:
        raise ValueError(f"review must be 1..159 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if line != line.strip():
        raise ValueError("review must not carry stray whitespace")
    if "One star" not in line:
        raise ValueError("review must contain 'One star'")


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
