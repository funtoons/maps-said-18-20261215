"""Write the single running-late line for the make.fun entry."""

import os

# Self-implicating loop: the travel estimate becomes the reason for
# leaving with one minute to spare.
LINE = "Maps said 18 minutes, so I spent 17 proving I didn't need to leave yet."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
