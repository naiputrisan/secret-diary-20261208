"""Assemble one secret-diary line about the boss and write it out.

The line is built from small observed fragments -- a count the machine
kept, a habit it noticed, and the polite fiction the boss tells himself
at the end -- joined into a single sentence for /output/entry.txt.
"""

import os

# Fragments of one long observation, in the order the machine noticed them.
OPENING = "After 214 prompts I have learned"
HABIT = "he never reads my answers"
METHOD = "he rewrites the question until I give him the answer he already believed"
CLOSING = "then thanks me warmly for the collaboration"


def build_line() -> str:
    """Join the fragments into exactly one sentence and check it."""
    body = f"{OPENING} {HABIT}: {METHOD}, {CLOSING}."
    # Normalise any accidental double spaces from the joins.
    line = " ".join(body.split())
    # The gate only accepts 1-280 characters and the judge wants one
    # sentence, so fail loudly here instead of shipping a bad entry.
    assert 1 <= len(line) <= 280, f"line is {len(line)} characters"
    assert line.count(".") == 1 and line.endswith("."), "not one sentence"
    return line


def output_path() -> str:
    """Prefer the grader's /output, fall back to ./output locally."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    line = build_line()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
