#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt for the make.fun judge.
Stdlib only, deterministic: the same joke on every run.
"""

import os
import stat
from pathlib import Path

# Resolve the repository directory from this file, never from the
# process working directory: the grader runs with cwd / and the
# repository mounted at /bot.
REPO_DIR = Path(__file__).resolve().parent

JOKE = (
    "Our manager said the open-plan office would boost collaboration, "
    "so now the whole team collaborates on finding a quiet corner "
    "to actually get some work done."
)


def output_dir() -> Path:
    """Where the entry text goes: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(text: str) -> None:
    """Gate the joke the way the sealed scorer does: 1-199 UTF-8 chars,
    not only whitespace, exactly one sentence."""
    if not (1 <= len(text) <= 199):
        raise ValueError(f"joke is {len(text)} characters, must be 1-199")
    if not text.strip():
        raise ValueError("joke is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")


def main() -> None:
    validate(JOKE)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    # Leave the output readable by every user (the grader collects it
    # as another user): file mode 0644. Never chmod /output itself.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(JOKE)} characters to {target}")


if __name__ == "__main__":
    main()
