"""Write the one-line late excuse for the make.fun entry."""

import os
from pathlib import Path


EXCUSE = (
    "Sorry I'm late — my toddler hid one shoe in the fridge, "
    "and I found it only after searching the oven like a detective."
)


def _env_dir(name: str, fallback: str) -> Path:
    """Read a harness directory from the environment, with a fallback."""
    return Path(os.environ.get(name, fallback))


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    _env_dir("MAKEFUN_INPUT_DIR", "/input")
    return _env_dir("MAKEFUN_OUTPUT_DIR", "/output") / "entry.txt"


def main() -> None:
    """Write the excuse, creating the output folder if needed."""
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError("excuse must fit the 1-140 character gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
