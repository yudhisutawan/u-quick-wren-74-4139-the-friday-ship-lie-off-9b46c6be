"""The Friday Ship Lie-Off entry.

Writes the winning one-liner to /output/entry.txt.
Stdlib only; writes nothing into the repository itself.

The line won the pairwise tournament in TOURNAMENT.md (18 candidates:
8 from Hermes, 10 local), beating the local best "4:59 escape" line and
the "lead-dev nod" line on Friday-specificity and laugh size.
129 characters, inside the 140-character gate.
"""

import os

ENTRY = (
    "I\u2019ll just push the hotfix now. If Sentry screams during happy hour, "
    "I'll rollback from my phone in the Uber. It builds character."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
