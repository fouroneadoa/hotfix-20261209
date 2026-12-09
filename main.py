"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to entry.txt: a conventional-commit subject for a
Friday 5 PM production hotfix. The line names what broke (a 17:02 deploy
double-charging customers) and that it is fixed (revert + refunds), in 79
characters, with the wit drawn from the hour itself: the refunds land
before Monday, because the weekend is the deadline.
"""

import os

ENTRY = "fix(checkout): revert the 17:02 deploy; 1,847 double-charges refunded by Monday"


def validate(text: str) -> None:
    """Enforce every gate in RULES.txt, loudly.

    Gate: /output/entry.txt is UTF-8 text of 1 to 100 characters, not only
    white space. Plus the judge brief's own bars, kept as hard checks so a
    bad line can never ship silently:
    - exactly one line, no trailing/leading blank space beyond the newline
    - reads as a genuine commit subject (conventional-commit scope prefix)
    - names what broke AND that it is fixed (revert + refunded)
    - restraint: no exclamation mark, no ticket noise, no filler
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    text.encode("utf-8")  # raises on non-UTF-8-encodable content
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-100")
    if not text.startswith("fix("):
        raise ValueError("entry must read as a genuine commit subject")
    if "revert" not in text or "refund" not in text:
        raise ValueError("entry must name the break and the fix")
    if "!" in text:
        raise ValueError("no exclamation marks: restraint")
    if "#" in text:
        raise ValueError("no ticket noise")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("no output dir: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
