"""Self-incriminating bug line entry: one line to /output/entry.txt."""
from pathlib import Path

ENTRY = "[BUG] Deleted production database to test the backup; backup was a screenshot from March, please advise urgently."

# 113 chars; the bounty allows at most 200 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
