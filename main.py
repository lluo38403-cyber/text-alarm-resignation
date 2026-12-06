"""Your Alarm Clock's Resignation Letter, In One Line: one line, no more than 199 characters, a real resignation with grievance, last day and handover.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line, no more than 199 characters, a real resignation with grievance, last day and handover. A real resignation letter in the clock's own voice: the grievance (4,000 snoozes, owner still hates mornings), the last day (effective tomorrow), and the handover (the neighbour's dog, who at least barks on time). Humour from how seriously the clock takes its job.
"""

import os

ENTRY = "I resign, effective tomorrow: after 4,000 snoozes you still hate mornings, so I'm handing the job to the neighbour's dog, who at least barks on time."

assert 1 <= len(ENTRY) <= 199
# No leading/trailing whitespace: the gate counts every character.
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
