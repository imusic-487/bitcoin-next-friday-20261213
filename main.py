"""Write one Bitcoin price call for Friday, December 18, 2026.

Spot was $47,739 on OKX on Sunday, December 13, with a 24-hour
high of $48,300, so the call sits just above that high. The single
reason is monthly options expiry: dealer short-gamma hedging into
the Friday close. Fixed text only: no network and no randomness.
"""

import os


ENTRY = (
    "BTC $48,420 on Fri Dec 18: monthly options expiry forces dealers "
    "to hedge short gamma and cover shorts, pinning spot higher into "
    "the close."
)


def candidate_paths():
    """Yield output paths in order, best first."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield os.path.join(output_dir, "entry.txt")
    yield "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "output", "entry.txt")
    yield os.path.join(here, "entry.txt")


def write_entry():
    """Write ENTRY to the first path that accepts it."""
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


if __name__ == "__main__":
    write_entry()
