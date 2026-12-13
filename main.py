import os

TEXT = (
    "You pinged 'quick q' at 2:07am, then demoed my fix at standup as "
    "'something I whipped up' — whip the next one up yourself."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
