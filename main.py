"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt (falling back to a
local output folder when /output is not writable, e.g. during local tests).
Standard library only, fully deterministic.
"""

import os

STEPS = (
    "1. Off the heat; don't stir or scrape. Spoon only the pale top "
    "layer into a clean bowl, leaving the scorched crust behind.",
    "2. Lay white bread on top, cover, rest 10 minutes — it drinks up "
    "the burnt smell.",
    "3. Lift off the bread, fluff gently with a fork — never mash — "
    "and serve.",
)


def entry_text() -> str:
    """Return the three-step rescue as one short text."""
    return "\n".join(STEPS)


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) <= 280, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
