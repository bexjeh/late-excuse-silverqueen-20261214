# SPDX-License-Identifier: MIT
"""Write the one-line excuse for being late to entry.txt."""

from os import environ as _late_excuse_environ
from pathlib import Path as _LateExcusePath

# A sendable apology: a specific toddler mishap with a dry little twist.
APOLOGY_LINE = "Sorry, I'll be 10 minutes late — my toddler hid one shoe in the laundry basket and is negotiating its release like a tiny hostage taker."


def deliver_late_excuse() -> None:
    """Write the apology line into the make.fun output directory."""
    output_folder = _LateExcusePath(_late_excuse_environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(APOLOGY_LINE, encoding="utf-8")


deliver_late_excuse()
