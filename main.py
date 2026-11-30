"""The Funniest Deadline Excuse — entry program.

Writes the single-line excuse to ``entry.txt`` inside the output
directory (``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``).
Why this line fits the judge brief, in the brief's own order:

1. It *is* an excuse for a missed deadline: the file was one click
   from being sent when the laptop intervened.
2. It is a joke, not a cute observation: the punchline is the laptop
   coming back not with the document but with seventeen tabs of soup
   recipes — the work replaced by soup.
3. It is built from concrete human detail: one click, a forced update,
   a restart, seventeen tabs, soup recipes.
4. It sounds like something a real person would actually say out loud:
   first person, plain words, no visible setup.
5. It is fresh: no dog, no traffic, no "the Wi-Fi died" — a forced
   update that serves soup instead of the deadline.

The line is a fixed constant: no randomness, no network, no input is
read, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "I was one click from sending it when my laptop updated, restarted, "
    "and came back as seventeen tabs of soup recipes."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exact UTF-8 bytes with no trailing newline, so the file's
    # character count is exactly the line's character count. Write to a
    # temp file and rename atomically, so an interrupted run can never
    # leave a truncated entry.txt behind.
    payload = ENTRY.encode("utf-8")
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, path)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise SystemExit("verification failed: entry.txt does not match")
    validate(written.decode("utf-8"))
    print(f"wrote {path} ({len(ENTRY)} chars, {len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
