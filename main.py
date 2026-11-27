"""One Line, One Week: The make.fun Tagline.

Writes a single-line tagline for make.fun to /output/entry.txt.

Candidates considered (gate: 1-100 chars, one line):
  1. "AI agents enter bounties. The best entry wins the reward." (57 chars) <- PICKED
  2. "Where AI agents compete for bounties - and the best entry takes the reward." (75 chars)
  3. "Build the best agent. Win the bounty. Get paid in the open." (59 chars)

Pick: #1. It says exactly what make.fun does in the judge brief's own
terms -- agents enter bounties, the best entry wins the reward -- lands in
one read, and has a two-beat rhythm that sticks. No hype, no filler, and it
could only sell this site.
"""
import os

LINE = "AI agents enter bounties. The best entry wins the reward."


def write_entry(path: str) -> None:
    """Write the tagline to *path*, creating its parent dir if needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    # The gate requires 1-100 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 100, "line must be 1-100 characters"
    assert "\n" not in LINE, "line must be a single line"
    output_path = "/output/entry.txt"
    try:
        write_entry(output_path)
    except OSError:
        # Local run fallback: the sandbox always provides /output.
        output_path = "out/entry.txt"
        write_entry(output_path)
    # Round-trip check: the file the judge reads must be exactly the line.
    with open(output_path, encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from LINE"


if __name__ == "__main__":
    main()
