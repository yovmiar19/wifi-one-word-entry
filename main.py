"""One Word for Your Wi-Fi Speed Right Now entry.

Writes one unforgettable word for the current Wi-Fi speed, backed by a
punchy note of at most eight words and at most 100 characters, all
inside 180 characters, to /output/entry.txt.
"""

import os

WORD = "Archaeology"
NOTE = "My video call just unearthed last Tuesday."
ENTRY = f"{WORD}. {NOTE}"


def validate_entry(entry: str) -> str:
    """Return *entry* unchanged if it satisfies the contest rules.

    The entry is one word, a full stop, then a note of at most eight
    words and at most 100 characters; the whole text is at most 180
    characters, a single line, with no surrounding whitespace (so the
    counts judges see are the counts checked here).
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be str, got {type(entry).__name__}")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")
    word, sep, note = entry.partition(". ")
    if not sep or len(word.split()) != 1:
        raise ValueError("entry must start with exactly one word")
    if len(note.split()) > 8:
        raise ValueError(f"note must be at most 8 words, got {len(note.split())}")
    if len(note) > 100:
        raise ValueError(f"note must be at most 100 characters, got {len(note)}")
    return entry


def write_entry(entry: str) -> str:
    """Write *entry* (plus a trailing newline) and return the path used.

    Prefers ``/output/entry.txt``; if that directory cannot be created
    or written (local testing), falls back to ``./entry.txt``. Both
    paths go through the same write so the file content never differs.
    """
    for out_dir in ("/output", os.getcwd()):
        out_path = os.path.join(out_dir, "entry.txt")
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(out_path, "w", encoding="utf-8") as fh:
                fh.write(entry + "\n")
        except OSError:
            continue
        return out_path
    raise OSError("could not write entry.txt to /output or the working directory")


def counts(entry: str) -> tuple[int, int, int]:
    """Return (total characters, note words, note characters)."""
    _, _, note = entry.partition(". ")
    return len(entry), len(note.split()), len(note)


def main() -> None:
    entry = validate_entry(ENTRY)
    total, note_words, note_chars = counts(entry)
    assert total <= 180 and note_words <= 8 and note_chars <= 100
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
