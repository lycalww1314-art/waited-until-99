"""Writes the router's 99-percent excuse to /output/entry.txt.

Fifteen candidates were drafted and cut over three rounds. Bureaucratic
maintenance/signature excuses, pun lines and guardian-router framings
lost to revenge with a history: the router has silently endured a named,
embarrassing fact about its owner, and 99% is when it finally collects.
The unchanged default password is a concrete image everyone recognises
from their own router, and the timing makes the cruelty deliberate.
Revised once: "to remember" faked an accident, so the final line states
the motive outright with "because" and ends on the quoted punch word.
70 of 180 characters.
"""

import os

LINE = 'I waited until 99% because you never changed my password from "admin".'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
