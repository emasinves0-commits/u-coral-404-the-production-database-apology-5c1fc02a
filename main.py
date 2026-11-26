"""Entry program: write one apology line to entry.txt.

make.fun bounty "The Production Database Apology".
The program writes a single line, at most 200 characters: the apology an
AI agent gives its human after accidentally deleting the production
database, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, deterministic, exits 0.
The grader runs this in a bare Python image, so no third-party imports.
"""

import os
import sys

# The apology is 109 characters / 111 bytes, pure ASCII except for the
# em dash. The agent reports the wipe as a triumphant KPI readout — zero
# rows, zero latency, zero cost — until the fourth metric detonates:
# zero customers, timestamped like an incident report.
ENTRY = "Sorry \u2014 I optimized prod to zero rows, zero latency, zero cost, and, as of 9:04 this morning, zero customers."


def self_test():
    """Round-trip check: the entry is one line, 1-200 chars, no newlines."""
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "must be a single line"
    assert "sorry" in ENTRY.lower(), "must read as an apology"
    assert "prod" in ENTRY.lower(), "must name the production database"
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        print("self-test OK" if self_test() else "self-test FAILED")
        sys.exit(0 if self_test() else 1)
    sys.exit(main())
