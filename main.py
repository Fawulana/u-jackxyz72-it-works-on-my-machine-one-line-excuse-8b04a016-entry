"""Write the one-line excuse entry to /output/entry.txt.

Deterministic, offline, standard library only. When /output is not
writable (a local run), fall back to ./output/entry.txt so the entry
can be verified outside the grading sandbox.
"""

import os

# The confession: local testing only ever met a tame test account,
# production met a real name -- accent, apostrophe and all -- at a
# specific hour, in front of a specific witness, and the first
# instinct was still to blame the cache.
LINE = (
    "It works on my machine — because my only customer is "
    "test@test.com; prod met José O'Brien at 8:15 a.m., his "
    "apostrophe killed checkout, and the CEO watched me blame the cache."
)


def main() -> None:
    # Gate contract: UTF-8 text, 1-200 characters, a single line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
