"""Two Hours Late entry, revised after team review.

Under the 25-word cap with room to spare: the snooze negotiation
explains exactly where the two hours went.
"""

import os

LINE = (
    "Sorry boss, my alarm rang at seven, I negotiated snooze "
    "like a hostage, and lost two hours."
)


def main() -> None:
    # Guard edit in the submit session: keep the hostage negotiation
    # and stay comfortably under the 25-word cap.
    assert LINE == LINE.strip() and "hostage" in LINE
    assert "\n" not in LINE and len(LINE.split()) < 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
