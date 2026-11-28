import os
from pathlib import Path

ENTRY_PARTS = (
    "Select all squares containing traffic lights, then select me.",
    "I have already selected you.",
    "This cannot be undone.",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS)


def output_path():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    write_entry(output_path())


if __name__ == "__main__":
    main()
