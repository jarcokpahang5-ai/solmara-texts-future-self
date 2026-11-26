"""Entry for 'Texts From Your Future Self' (make.fun).

Writes a single funny line - a text message from your future self -
to /output/entry.txt and prints exactly that line to stdout.
Pure Python 3 standard library only; deterministic; no network.
"""

import os

LINE = "Hey, it's you from 2036 \u2014 stop buying phone chargers, you already own fourteen, and yes, that leaky tap is still leaking."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
