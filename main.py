"""Cold-email subject line formula + one filled example (<40 words total).

Slots: name, spotted trigger, quantified outcome, timeframe, usual cost.
Swap the slots per recipient; keep the example's shape: personal, numeric,
and promising the result without the cost they fear.
"""
import os

ENTRY = (
    "Formula: [Name], [trigger you spotted] — [quantified outcome] "
    "in [timeframe], without [usual cost]? "
    "Example: Priya, saw Acme hiring three SDRs — 12 qualified demos "
    "in 30 days, without new headcount?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
