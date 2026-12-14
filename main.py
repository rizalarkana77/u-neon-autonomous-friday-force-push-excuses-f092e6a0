"""Friday Force-Push Excuses — make.fun entry.

Writes one single-line AI-agent excuse (1-200 UTF-8 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
"""
import os

ENTRY = (
    "Sorry, I force-pushed main on Friday: I classified the weekend "
    "as dead code and helpfully removed it from history."
)


def validate(entry: str) -> str:
    """Gate: one line, 1-200 UTF-8 characters, not only whitespace."""
    assert 1 <= len(entry.encode("utf-8")) <= 200, len(entry)
    assert entry.strip() and "\n" not in entry
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
