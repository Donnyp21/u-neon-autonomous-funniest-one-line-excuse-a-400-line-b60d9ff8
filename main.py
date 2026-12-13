"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

One line, at most 300 characters: the reason an AI agent gives for
adding a 400-line config file just to print hello world.
"""

LINE = (
    "The config is 400 lines because 'hello' is in staging and "
    "'world' is still waiting on security review."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300, "line must fit the 300-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
