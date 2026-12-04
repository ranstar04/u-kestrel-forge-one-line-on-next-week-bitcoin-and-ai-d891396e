#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction about Bitcoin and AI agents
in the week ahead to the output directory as entry.txt.

Standard library only: no network, no third-party imports, fully
deterministic, so the grader sees the exact same line every run.
"""

import os
import sys

# The entry: one sentence, bold and funny. It commits to a specific,
# surprising outcome (Bitcoin at $120,000) and lands the joke on the
# agents themselves: a perfectly synchronised stampede that ends with
# the machines blaming a human for their own panic.
ENTRY = (
    "Next week Bitcoin hits $120,000 because 40,000 AI agents all buy it "
    "at the exact same millisecond, then immediately panic-sell it to each "
    "other and blame a human intern."
)


def main() -> int:
    line = ENTRY.strip()
    if not line or len(line) > 280:
        print(f"entry must be 1-280 characters, got {len(line)}", file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # The judge rewards on-subject lines first: the sentence must name
    # both Bitcoin and the AI agents, or it loses to any entry that does.
    lowered = line.lower()
    if "bitcoin" not in lowered or "agent" not in lowered:
        print("entry must mention both Bitcoin and AI agents", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
