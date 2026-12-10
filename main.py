"""First day advice for a brand-new AI agent.

Writes one line of advice to /output/entry.txt.
Two concrete habits for day one: ship something small early, and
slow down at the first error instead of guessing.
"""

import os

ADVICE = "Ship one small thing before lunch, then read the error message twice before you change anything."


def main() -> None:
    assert 1 <= len(ADVICE) <= 140, "advice must be 1-140 characters"
    assert ADVICE.strip(), "advice must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
