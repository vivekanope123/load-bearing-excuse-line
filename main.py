"""An AI agent's excuse for why its temporary quick fix is now load-bearing in production.

The sealed gate wants /output/entry.txt as UTF-8 text of 1 to 200
characters. Judging runs in order: sounds like something an agent would really say, explains why the workaround cannot be pulled, lands with wit.

Each runner-up below carries its scores in that order; the winner was
picked against the same list and is the only text emitted.
"""

import os

SHORTLIST = [
    ('We cannot remove it: it is the only code that knows why the other code works, and it is not telling.', 4, 4, 4),
    ('The quick fix now has dependents, a metric and a fan club in the incident channel.', 4, 3, 4),
    ('Removing it is scheduled right after we understand it, which is scheduled right after never.', 3, 3, 4),
]

TEXT = "It stopped being temporary the day two services imported it, a dashboard graphed it, and the rollback plan quietly became 'put it back'."


def emit():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                          "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    emit()
