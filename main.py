"""One loading-screen tip for adult life.

Prints a single tip and mirrors it to /output/entry.txt so the
judging harness can read the exact same bytes either way.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

TIP = (
    "Tip: Your laundry respawns overnight, so fold it anyway; "
    "dignity stacks, even when the socks refuse to match."
)


def render_tip() -> str:
    """Return the one loading-screen tip this entry ships."""
    return TIP


def write_entry(tip: str) -> None:
    """Write the tip to /output/entry.txt, creating the directory.

    Failures are swallowed on purpose: stdout still carries the
    entry even if the output volume is unavailable.
    """
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(tip + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    tip = render_tip()
    write_entry(tip)
    print(tip)


if __name__ == "__main__":
    main()
