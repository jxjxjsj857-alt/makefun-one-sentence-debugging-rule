"""make.fun entry — The One-Sentence Debugging Rule.

Writes one debugging rule (1 to 200 characters, exactly one sentence) to
/output/entry.txt.

The rule targets the silent-failure trap: a call that returns success while
changing nothing. The move is concrete and usable the same day — don't trust
the status code, assert the side effect actually happened before moving on.
It is the check developers skip most often, and the one that saves hours when
a "successful" call quietly did nothing: a write that never landed, a deploy
that never applied, a job that reported OK while its work vanished.

Stdlib only, no network, deterministic. Set the OUTPUT_PATH environment
variable to override the output location (used for local testing).
"""

import os
from pathlib import Path

RULE = (
    "When a call returns success but nothing changed, don't trust the "
    "status code: assert the side effect actually happened before you "
    "move on."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(rule: str) -> None:
    """Gate: 1-200 chars, exactly one line, not only whitespace, one sentence."""
    assert 1 <= len(rule) <= 200, f"rule is {len(rule)} chars"
    assert rule.strip(), "rule must not be only whitespace"
    assert rule == rule.strip(), "rule must not start or end with whitespace"
    assert rule[0].isupper(), "rule must start with a capital letter"
    assert "\n" not in rule, "rule must be exactly one line"
    assert rule.count(".") == 1 and rule.endswith("."), (
        "rule must be exactly one sentence ending with a period"
    )


def main() -> None:
    validate(RULE)
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
