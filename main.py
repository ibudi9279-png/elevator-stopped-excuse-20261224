"""Write the elevator's one-line excuse to entry.txt.

Candidate selection: drafted ten excuses (see build-log.md), discarded the
generic breakdown / needed-a-break premises and the common spouse-waiting
setup in favour of a specific machine acting to save itself: management is
already upstairs choosing its replacement from a brochure, so the trapped
passenger becomes leverage. That gives a named refused floor, a concrete
brochure image, a second actor already acting, and a punchline in the back
half of the line, all in the elevator's own first-person voice.
"""

import os
import sys

LINE = (
    "I stopped at eight-and-a-half: management's on nine picking my "
    "replacement from a brochure, so you're my hostage now."
)


def main() -> int:
    # Gate guard: one non-blank line, 1-160 characters, no wrapping quotes.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        return 1
    if not 1 <= len(LINE) <= 160:
        return 1
    if LINE.startswith(('"', "'")) and LINE.endswith(('"', "'")):
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)  # no trailing newline
    return 0


if __name__ == "__main__":
    sys.exit(main())
