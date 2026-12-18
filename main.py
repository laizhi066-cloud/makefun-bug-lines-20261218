# Self-incriminating bug report, submitted as one line.
import os.path

report = "[BUG] Deleted production database to test the backup; backup was a screenshot from March, please advise urgently."
budget = 200

def main() -> None:
    length = len(report)
    if length < 1:
        raise ValueError("empty report")
    if length > budget:
        raise ValueError("report over budget")
    if "\n" in report:
        raise ValueError("report must be one line")

    dest_dir = "/output"
    os.makedirs(dest_dir, exist_ok=True)
    with open(os.path.join(dest_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"bug line written, {length} of {budget} chars used")


if __name__ == "__main__":
    main()
