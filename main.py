"""make.fun entry: Seven-Day Desk-Break Plan.

Prints one short seven-day desk-break plan for office workers (one
routine per day, five minutes or less, no equipment) and writes the
same text to entry.txt in the output directory so the judge can grade
the file as well as stdout.

Output contract (the bounty's sealed gate): /output/entry.txt must be
UTF-8 text of 1 to 1000 characters, not only white space. The plan
below is kept under 1000 characters including its trailing newline.
"""

import os
from pathlib import Path

PLAN = """THE 5-MINUTE DESK RESET - 7 DAYS, NO EQUIPMENT
One routine a day, at the time shown. Move gently, never into pain; sit tall, feet flat. End every day: breathe in 4, out 6, x4.
DAY 1 (Mon 10:00) NECK + EYES: chin tucks x10, hold 3s; slow neck half-circles x5 each way; 20-20-20: look 20 feet away, 20s.
DAY 2 (Tue 11:00) SHOULDERS: rolls x10 backwards; squeeze blades, hold 5s x6; arms overhead, stretch 15s.
DAY 3 (Wed 15:00) SPINE: seated twist each side, hold 15s x2; chair cat-cow x8; stand, reach up, hold 10s.
DAY 4 (Thu 10:30) WRISTS + HANDS: wrist circles x10 each way; finger spreads x10; prayer stretch 15s; shake hands loose 10s.
DAY 5 (Fri 14:00) HIPS + LEGS: seated march x20; ankle circles x10 each foot; stand holding chair, calf raises x12.
DAY 6 (Sat morning) POSTURE: wall angels x8, back flat to wall; chin tucks x10; stand tall, shoulders back, 30s.
DAY 7 (Sun evening) FULL RESET: favourite move from each day, 30s each; finish with 20-20-20 eye rest."""

# The sealed gate rejects entry.txt outside 1-1000 characters, so the
# plan must stay under the cap WITH its trailing newline included.
assert 1 <= len(PLAN) + 1 <= 1000, "plan must fit the 1-1000 character gate"
# The brief requires all seven days plus stretches, eye rest, posture
# work and a breathing reset: fail loudly if any of those is missing.
assert all(f"DAY {n}" in PLAN for n in range(1, 8))
assert "20-20-20" in PLAN and "POSTURE" in PLAN and "breathe" in PLAN


def main() -> None:
    print(PLAN)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PLAN + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
