"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence proving its writer is a human, not an AI
agent trying to pass a test, to /output/entry.txt.
"""

SENTENCE = (
    "I once spent twenty minutes arguing with a parking meter, won nothing, "
    "and still fed it a coin out of pure guilt."
)


def main() -> None:
    # The gate requires one sentence, at most 25 words, 1-250 characters.
    assert SENTENCE.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(SENTENCE) <= 250, "entry must be 1-250 characters"
    assert len(SENTENCE.split()) <= 25, "entry must be at most 25 words"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
