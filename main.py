"""Friday 5 PM Hotfix entry.

Writes one git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt, as required by the make.fun bounty.
The output is fixed, deterministic, and one line long.
"""

from pathlib import Path

ENTRY = "fix(checkout): revert Friday 4:58 deploy; it double-charged cards"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
