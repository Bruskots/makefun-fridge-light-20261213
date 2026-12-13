"""Your Fridge Light Saw Everything at 3 A.M.

One line, spoken by the fridge light: the leftover being eaten, the
excuse mumbled at the open door, who gets blamed at breakfast, and a
final clause that turns the excuse inside out.
"""

import os

# The whole entry, polished: the roommate's cold pad thai names the
# leftover, the fallen label is the mumbled excuse, her boyfriend
# takes the blame at breakfast, and the last clause turns it — the
# light watched the label get stuck on the milk.
LINE = (
    "3 a.m.: you're eating your roommate's cold pad thai — "
    "'the label fell off.' You'll blame her boyfriend at breakfast; "
    "I watched you stick it on the milk."
)

MAX_CHARS = 160


def entry_text() -> str:
    """Return the one line, refusing anything the gate would refuse."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry line is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> None:
    text = entry_text()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"({len(text)} characters, written to {path})")


if __name__ == "__main__":
    main()
