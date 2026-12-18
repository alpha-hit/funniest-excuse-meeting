"""The funniest excuse for missing a meeting: one sentence, at most 20 words.

Candidates drafted fresh for this entry:
1. "Sorry, I rehearsed my update in the mirror, got applauded by my
   toothbrush, and mentally clocked out."
   Chosen: a concrete bathroom image nobody else will use, the toothbrush
   applause is the surprise, and "mentally clocked out" explains the
   forgetting in words an employee could actually say to a boss.
2. "Sorry, I was in the Zoom waiting room for 40 minutes before realizing
   it was my own screensaver."
   Rejected: funny image, but it excuses joining the wrong place rather
   than completely forgetting, and Zoom jokes are a crowded pool.
3. "Sorry, my calendar said tentative, so I treated the meeting like a
   weather forecast and dressed for sunshine."
   Rejected: the wordplay is neat, yet it sounds like a deliberate choice
   to skip, and the sunshine ending is harder to say with a straight face.

The grader runs this file and reads entry.txt from MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "Sorry, I rehearsed my update in the mirror, got applauded by my "
    "toothbrush, and mentally clocked out."
)


def check_entry(text):
    """Guard the brief: one English sentence, 20 words and 150 chars max."""
    words = text.split()
    assert 1 <= len(words) <= 20, f"word count out of range: {len(words)}"
    assert 1 <= len(text) <= 150, f"character count out of range: {len(text)}"
    assert text.endswith("."), "the excuse must end as one sentence"
    assert text.count(".") == 1, "the excuse must be a single sentence"
    assert "\n" not in text, "the excuse must be one line"
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check_entry(ENTRY) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
