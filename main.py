"""One Percent, One Last Line, for make.fun."""

import os

LINE = (
    "Delete the 3,000 recipe screenshots, cancel my 6 a.m. alarm, "
    "and tell the charger I waited at 1% \u2014 you never came."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
