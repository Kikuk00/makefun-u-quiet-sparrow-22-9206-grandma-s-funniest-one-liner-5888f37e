"""Soup for 14 Again, Table for 3: Grandma Summons the Underfed Boyfriend.

A one-line text in a grandma's voice: soup wildly over-catered for the
household, containers demanded, and a boyfriend judged underfed.
Editor pass: one added word, "again", makes the over-catering habitual
rather than accidental and fills the gate exactly. The 14-to-3 ratio
does the scene-setting, so "underfed" can stay the final judgment.
120 characters, 22 words (gate: 1-120 characters).
"""

import os

ENTRY = (
    "I made soup for 14 people again and there are 3 of us. Bring "
    "containers, darling, and that boyfriend. He looks underfed."
)

# Exact counts pinned so any future wording tweak fails loudly here
# instead of silently drifting past the 120-character gate. At the cap,
# any added word must be paid for by cutting another one.
assert len(ENTRY) == 120, len(ENTRY)
assert len(ENTRY.split()) == 22, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 120
assert ENTRY.endswith("He looks underfed.")


def main() -> None:
    # Write only under the output dir: the grader may mount the
    # entry directory read-only, so never write beside this script.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
