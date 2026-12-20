"""Write the Wi-Fi router's confession for the make.fun bounty.

One deadpan line: the router does not die by accident at 11:47 p.m. --
that is when every screen in the house demands 4K at once, and it has
one blinking light and no union. Specific, absurd, deadpan -- and
short enough to land in two seconds.
"""

import os

LINE = (
    "I don't die at 11:47 p.m. by accident \u2014 that's when your TV, "
    "laptop and doorbell all demand 4K at once, and I have one "
    "blinking light and no union."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
