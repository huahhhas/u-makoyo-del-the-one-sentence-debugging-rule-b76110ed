#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

Deterministic, stdlib only, no network. The rule is a single sentence of
at most 200 characters: it names one real trap (a bug that will not
reproduce) and hands over a concrete same-day move (diff the two
environments -- code, config, data, versions -- because the bug lives in
the delta, not in the code you keep rereading).
"""

import os

SENTENCE = (
    "When a bug won't reproduce, stop rerunning it and diff the two "
    "environments — code, config, data, versions — the bug lives in the "
    "delta, not in the code you keep rereading."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
