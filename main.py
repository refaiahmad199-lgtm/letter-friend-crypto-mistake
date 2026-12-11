import os

ENTRY = """Dear friend,

I know that sick, hot feeling - refreshing your wallet at 2 a.m., hoping the balance will apologise and come back. It won't, and that doesn't make you foolish; it makes you new at something designed to move faster than your nerves.

Here's the one rule I keep now: before I send anything, I say the amount out loud and ask, 'If this vanished, would I still sleep tonight?' If not, I send $1 first and wait. Boring saved me more than clever ever did.

Eat something, close the app, and let tomorrow-you decide. I'm still in your corner.

- Me"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
