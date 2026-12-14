"""Write the alarm clock's one-line excuse for the make.fun judge."""

import os

LINE = (
    "I did ring — you negotiated like a hostage negotiator, "
    "won nine snoozes, then blamed the hostage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
