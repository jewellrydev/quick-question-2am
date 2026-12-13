"""One Line to Your Boss You'd Never Send.

Draft thinking: name the exact moment, end on a consequence that
lands on a person. Candidates: Friday 6:04 'quick question' and
naming the weekend after him (metaphor, no consequence); 2 a.m.
ping answered at 9 by a resume with his name under 'reason for
leaving' (specific time, real consequence). Starting with the
Friday version, then revising to the resume version.
Gate: /output/entry.txt, 1-200 characters, single line.
"""

import os

ENTRY = (
    "At 2 a.m. you pinged 'quick question?' - so at 9 I updated "
    "my resume, and your name is now under 'reason for leaving.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
