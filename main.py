"""Four Words, One Room: The Line You Said Out Loud.

A deterministic, standard-library-only program that writes a single
original line to /output/entry.txt: one sentence of context, then the
direct-speech line a person said out loud in a room and immediately
regretted.

The text is fixed: no input, no network, no randomness, so the same
bytes are produced on every run. The room is a job interview going
well; the regret is instant, because the one-word answer to "what is
your biggest weakness?" is the interview itself.
"""

import os

# Context sentence + quoted line. The quoted line is one word long,
# which is the joke: asked for a weakness, the speaker names the
# room. Invented here; 1-140 characters per the gate.
LINE = (
    "The interview was going great until they asked about my "
    "biggest weakness. 'Interviews.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
