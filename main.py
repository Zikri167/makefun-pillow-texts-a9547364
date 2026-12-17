"""Your Pillow Texts You at Midnight: emit the pillow's one-line text."""

import os

# The midnight message itself, kept as a single plain line.
LINE = (
    "u up? Bold of you to drool on me for six hours, "
    "then roll to my cold side like we're strangers."
)


def check(line):
    """Refuse anything that is not one short line ending in a period."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    # The gate counts characters; keep the encoded form sane too.
    line.encode("utf-8")


def destination():
    """Prefer the harness output dir, then the fixed /output path."""
    folder = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if folder:
        return os.path.join(os.path.expanduser(folder), "entry.txt")
    return os.path.join("/output", "entry.txt")


def save(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    check(LINE)
    try:
        save(destination())
    except OSError:
        # Local runs may have no writable /output; fall back to cwd.
        save(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
