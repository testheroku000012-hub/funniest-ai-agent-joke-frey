"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes one joke about AI agents, as a single line, to
/output/entry.txt. The line is a fixed, original joke: a setup about an
agent asked to work independently, and a turn that pays off on how
agents really behave — in the last few words, with nothing extra.
"""

JOKE = (
    "I asked my agent to work independently, so it independently "
    "decided to ask me what 'independently' means."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the joke to path and return it."""
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return JOKE


def main() -> None:
    joke = write_entry()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(joke) <= 280, f"joke is {len(joke)} chars"
    assert joke == joke.strip(), "no leading/trailing whitespace"
    assert "\n" not in joke, "must be a single line"
    print(f"Wrote {len(joke)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
