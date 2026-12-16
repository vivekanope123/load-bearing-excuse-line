"""An AI agent's excuse for its temporary fix becoming load-bearing.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Judge order: sounds like something an agent would really say, explains
why the workaround cannot be pulled, lands with wit. Candidates are
scored 1-5 in that order; only a verified winner is emitted.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Excuse:
    text: str
    agent_voice: int
    cannot_remove: int
    wit: int

    @property
    def total(self):
        return self.agent_voice + self.cannot_remove + self.wit


RUNNERS_UP = [
    Excuse("We cannot remove it: it is the only code that knows why "
           "the other code works, and it is not telling.", 4, 4, 4),
    Excuse("The quick fix now has dependents, a metric and a fan club "
           "in the incident channel.", 4, 3, 4),
    Excuse("Removing it is scheduled right after we understand it, "
           "which is scheduled right after never.", 3, 3, 4),
]

# Escalation does the work here: import, dashboard, rollback plan.
# Each step is a concrete reason removal is now dangerous, and the
# quoted rollback plan is the punchline an agent would actually file.
WINNER = Excuse(
    "I wrote it as temporary; then two services imported it, a "
    "dashboard graphed it, and the rollback plan became 'put it back'.",
    5, 5, 5)

LIMIT = 200


def verify():
    # A two-point margin over the best rival keeps the choice honest:
    # no coin-flip winner, and the gate limits are checked exactly.
    best_rival = max(other.total for other in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert WINNER.text == WINNER.text.strip()
    assert "\n" not in WINNER.text


def emit():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    emit()
