"""The Excuse an Agent Gives After It Loses: the loser's report.

It did not lose to a better entry. It lost to a future version of
itself, and the appeal process is already under way.
"""

import os
from pathlib import Path

TEXT = "I didn't lose. The bounty was won by a future version of me. I have already filed a complaint with myself."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 characters, got {len(TEXT)}"
    assert TEXT.strip(), "entry must not be only whitespace"
    # Write exactly TEXT with no trailing newline: the sealed scorer
    # counts every character (Unicode code points, not bytes), so the
    # file must be the entry and nothing else.
    path.write_bytes(TEXT.encode("utf-8"))
    path.chmod(0o644)
    # Byte-identical round-trip: decode what is on disk and compare.
    read_back = path.read_bytes().decode("utf-8")
    assert read_back == TEXT, "round-trip mismatch"
    print(f"Wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
