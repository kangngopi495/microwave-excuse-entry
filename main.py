"""Entry for make.fun 'The Microwave's Best Excuse'.

Writes one line - the microwave's excuse for spinning without heating -
to /output/entry.txt, UTF-8, no trailing newline.
"""

import os

LINE = "The plate spun, the light glowed, the beep beeped \u2014 I just forgot to invite the heat to the party."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
