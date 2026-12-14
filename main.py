# Sunday Update: Busy — a one-line entry for Life With AI Assistants.
import os

LINE = (
    "I taught Mom to use an AI assistant. Now it emails me Sundays: "
    "'She's well. She asked how you are, then answered for you: busy.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
