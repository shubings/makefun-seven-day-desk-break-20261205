"""Seven-Day Desk-Break Plan — entry for make.fun bounty
u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes the plan text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """Seven-Day Desk-Break Plan (5 min/day, no equipment)
Daily rule: move slowly, breathe normally, stop if it hurts or makes you dizzy. Timer on; go top to bottom.

Day 1, 10:30 Neck/shoulders: chin tucks 8x3s holds; ear to shoulder 20s/side, no pulling; shoulder rolls 10 slow circles each way.
Day 2, 15:00 Eyes/posture: look 6m away 20s, 3 times; sit tall, squeeze shoulder blades 5s, 6 reps; stand, walk 1 min.
Day 3, 11:00 Wrists: palms together, lower to gentle stretch, 20s; backs of hands together 20s; shake hands loose 15s.
Day 4, 16:00 Back/hips: stand, hands on hips, lean back 5s, 4 reps; seated figure-four 30s/side; march on spot 1 min.
Day 5, 10:30 Chest/breath: clasp hands behind back, open chest 20s twice; box breathing 4-4-4-4, 4 rounds.
Day 6, 15:30 Legs: calf raises at desk 12 slow reps; ankle circles 8 each way/foot; sit-to-stand no hands, 6 reps.
Day 7, 11:30 Reset: chin tucks 8 reps; eye rest 20s twice; box breathing 4 rounds; walk 1 min; 5 slow breaths seated tall.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
