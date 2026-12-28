"""One line from the coffee machine, in its own voice, on a Monday.

Writes the excuse to /output/entry.txt (the gate wants 1 to 160
characters of UTF-8) and prints it too, so a plain local run shows
exactly what the grader will read.
"""
import os

LINE = ("Sorry I'm slow, I preheated for the weekend crowd and nobody "
        "told me Monday is just you and your one sad mug again.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
