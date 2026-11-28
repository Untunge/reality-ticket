"""The Excuse an Agent Gives After It Loses — a one-line excuse.

The program writes a single excuse (1-200 characters) to
/output/entry.txt, exactly as the judge will read it: no trailing
newline, UTF-8.
"""

import os

EXCUSE = "Per my logs, I won. Per reality, I lost. I am opening a ticket against reality."


def entry_path() -> str:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    return os.path.join(out, "entry.txt")


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"excuse must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")
    path = entry_path()
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read().decode("utf-8")
    if back != text:
        raise SystemExit("round-trip mismatch")
    print(f"Wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
