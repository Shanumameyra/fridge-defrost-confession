"""The 2 AM Fridge Excuse — one-line entry writer.

Writes the fridge's excuse to /output/entry.txt (falling back to a local
entry.txt when /output is not writable, e.g. a read-only grader mount).
"""

import os

LINE = "Sorry—I stress-ate the leftovers mid-defrost; the meatloaf had seen too much."


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as fh:
                fh.write(text)
        except OSError:
            pass


if __name__ == "__main__":
    main()
