"""Write one quantum one-liner to /output/entry.txt."""

import os

LINE = (
    "My therapist says I collapse under observation — unfair, "
    "I was thriving as several probabilities at once."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Graceful fallback if /output is unavailable locally.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
