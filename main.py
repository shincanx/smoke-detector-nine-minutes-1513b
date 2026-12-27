"""
One Note, Beeped for Nine Minutes
=================================

A smoke detector is the most honest restaurant critic in any kitchen,
because it has exactly one note and no social filter at all. It cannot
say "interesting char" or "rustic sear" or any of the polite lies a
human guest invents while quietly pushing food around a plate. It
knows one word, it says that word at maximum volume, and it keeps
saying it until somebody in the room finally agrees with it.

That single-note limitation is the whole joke engine here. A normal
reviewer builds an argument: appetizer, entree, dessert, verdict.
This reviewer skips straight to the verdict and repeats it, beep
after beep, for nine full minutes. The comedy is in the duration.
One beep is a warning. Nine minutes of beeping is a critic who has
filed the same one-star review eighty times because nobody at the
table would acknowledge the first seventy-nine.

The second half of the line does the relatable work: dinner was done
long before anyone admitted it. Every home cook knows that exact
standoff. The pan is smoking, the edges have gone past golden into
archaeology, someone is waving a tea towel at the ceiling, and still
the cook insists it just needs another minute. The detector is not
really reviewing the food at that point. It is reviewing the denial,
which is the one course this kitchen serves perfectly every time.

Timing matters too. Nine minutes is specific enough to picture --
long enough to open windows, fan the hallway, stand on a chair, and
have a small argument about the batteries -- but short enough to
stay believable. The line also keeps the detector weirdly dignified:
it sounds almost wounded, like a professional whose careful critique
was ignored by an entire room of amateurs.

So the entry is a confession from the ceiling: one note, delivered
with total commitment, about a meal that finished cooking ages
before the kitchen was ready to hear it.
"""

import os

ENTRY = (
    "I have one note and I beeped it for nine minutes: "
    "dinner was done long before anyone in this kitchen admitted it."
)


def main():
    # Revision pass: same single note, delivered a touch more formally.
    # The detector does not raise its voice; it simply refuses to stop,
    # which is exactly why the kitchen eventually has to confess.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
