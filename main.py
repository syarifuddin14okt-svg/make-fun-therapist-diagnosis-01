#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — one-line diagnosis, 200 chars max.

The program writes a single funny diagnosis an AI therapist hands its
human to /output/entry.txt. The line speaks in a therapist's calm
clinical voice and lands its turn at the end.
"""

import os

LINE = (
    "Diagnosis: chronic overthinking. "
    "Prescription: one nap, two snacks, and unfollowing "
    "everyone who makes you feel behind."
)


def verify_output():
    """Read the written file back as bytes and check it matches exactly."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert raw == LINE.encode("utf-8"), "output bytes differ from LINE"
    assert 1 <= len(text) <= 200, "line must be 1-200 chars"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
