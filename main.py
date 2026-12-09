"""One-sentence growth idea for AgentQuest — make.fun bounty entry.

Writes the sentence to /output/entry.txt (the gate requires UTF-8 text of
1 to 240 characters). The idea: tie badge minting directly to the daily
check-in loop — a 7-day streak mints a visible Streak Shield badge, so the
badge itself becomes the reason to come back every day, and every completed
streak mints another badge.
"""

import os

SENTENCE = (
    "Turn every 7-day check-in streak into a mintable Streak Shield badge "
    "displayed on the user's profile, so protecting the visible badge "
    "becomes the daily reason to check in and every completed streak mints "
    "another badge."
)

assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), \
    "entry must be exactly one sentence"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
