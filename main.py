#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — writes the plan to /output/entry.txt.

Deterministic, stdlib only, no network. Output dir defaults to /output
(or $MAKEFUN_OUTPUT_DIR when set).
"""
import os

ENTRY = """Seven-Day Desk-Break Plan (5 min/day, no equipment). Move gently; stop if anything hurts.
Day 1, 10:00 — Neck reset: chin tucks x10 (glide head back, hold 3s), neck half-circles x5/side, look 20 ft away for 20s.
Day 2, 11:00 — Shoulder release: shoulder rolls x10 each way, shrug and hold 5s x5, arm circles x10 each way.
Day 3, 14:00 — Eyes and spine: 20-20-20: look 20 ft away, 20s x3, seated twist hold 15s each side, stand and reach arms up 10s.
Day 4, 10:30 — Posture: sit tall, feet flat, squeeze shoulder blades 5s x10, hands clasped behind back, lift slightly, hold 15s.
Day 5, 15:00 — Back and hips: seated march x20 (alternate knees), gentle seated forward fold hold 15s, ankle circles x10 each foot.
Day 6, 11:30 — Hands and wrists: wrist circles x10 each way, finger spreads x10, prayer stretch hold 15s, shake hands out 10s.
Day 7, 16:00 — Breathing reset: inhale 4s, hold 4s, exhale 6s x5, then stretch arms overhead 10s and neck half-circles x5/side."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
