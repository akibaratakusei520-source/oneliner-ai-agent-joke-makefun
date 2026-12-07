"""Entry for make.fun's "One-Liner Open: The Funniest AI Agent Joke".

The program writes ONE line (at most 280 characters) to
/output/entry.txt: the funniest joke about AI agents -- how they
talk, reason, apologize and confidently get things wrong. The
line is stitched from three fragments so the timing survives:
entry.txt receives one unbroken sentence, punchline last.
"""
import os

LINE = (
    "I apologized twice, cited three papers that don't exist, fixed "
    "the bug in four seconds -- then spent forty minutes explaining "
    "my reasoning to a user who only asked for the bug fixed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
