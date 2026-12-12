"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router speaks for itself: the drop lands at the cruellest moment
(99% upload), the culprits are router-specific (the neighbour's
microwave, 14 devices, one blinking red light), and the twist names
it a tiny coup. 122 characters, inside the 200-character gate.
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry, I dropped you at 99% upload: your neighbour's microwave, "
    "14 devices, and one blinking red light staged a tiny coup."
)

assert len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert "99% upload" in ENTRY and "microwave" in ENTRY
assert ENTRY.endswith("staged a tiny coup.")
# Revision after running it: router voice, 99% timing and the coup
# twist all survive; no extra clause needed.
assert "14 devices" in ENTRY and "blinking red light" in ENTRY

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
