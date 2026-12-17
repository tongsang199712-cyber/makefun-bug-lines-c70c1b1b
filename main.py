"""Entry for make.fun bounty: Self-Incriminating Bug Lines.

Writes one line to /output/entry.txt: the subject line of a software bug
report in which the reporter is obviously the one at fault.
"""

import os

LINE = (
    "BUG: Printer printed 47 boarding passes after I clicked Print 47 "
    "times because nothing was happening"
)


def check_gate(text):
    """Assert the sealed gate: UTF-8 text, 1-200 chars, single line, non-blank."""
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    assert 1 <= len(text) <= 200, f"line must be 1-200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only white space"
    return encoded


def output_path():
    """Return the path to write, probing writability and falling back locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(".", "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
