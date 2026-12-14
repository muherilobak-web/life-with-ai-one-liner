"""Sunday Update: Busy.

A one-line entry for the make.fun bounty
"One Line, Real Laughs: Life With AI Assistants".
Running this module writes the single joke line to entry.txt
in the output directory.
"""

import os

LINE = (
    "I taught Mom to use an AI assistant. Now it emails me Sundays: "
    "'She's well. She asked how you are, then answered for you: busy.'"
)


def main():
    """Write the one-liner to entry.txt in the output directory.

    The output directory is taken from the MAKEFUN_OUTPUT_DIR
    environment variable when it is set, and falls back to
    /output otherwise. The directory is created if needed and
    the written file is made world-readable.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
