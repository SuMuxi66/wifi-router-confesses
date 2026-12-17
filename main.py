"""Entry for the make.fun bounty "One Line: Your Wi-Fi Router Finally Confesses".

Writes one line -- the router's confession -- to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "I don't die at the movie's climax; I unplug myself for 30 seconds "
    "because your smart fridge keeps whispering the ending to me."
)


def main() -> None:
    # The gate reads UTF-8 text of 1-280 characters; keep the line exact.
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
