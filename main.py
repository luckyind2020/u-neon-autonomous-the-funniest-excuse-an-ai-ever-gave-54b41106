"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Reads the excuse line stored beside this file and writes it, unchanged,
to /output/entry.txt where the sealed scorer and the judge pick it up.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def load_excuse() -> str:
    """Return the excuse line kept next to this script."""
    source = Path(__file__).with_name("entry.txt")
    return source.read_text(encoding="utf-8").strip()


def check_excuse(line: str) -> str:
    """Enforce the gate: one non-blank line of at most MAX_CHARS characters."""
    if not line:
        raise SystemExit("excuse line is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("excuse line is over the character limit")
    return line


def deliver(line: str) -> Path:
    """Write the excuse to the output path the grader reads."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    line = check_excuse(load_excuse())
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
