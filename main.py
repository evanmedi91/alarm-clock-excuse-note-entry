"""I Rang, You Negotiated - alarm clock excuse note entry, revised."""
import os

NOTE = (
    "I did ring; you snoozed me nine times, called me dramatic, and then "
    "acted betrayed by the one clock that kept its promises."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
