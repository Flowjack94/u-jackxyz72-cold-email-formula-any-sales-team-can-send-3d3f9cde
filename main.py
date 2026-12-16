"""Cold email formula any sales team can send: writes /output/entry.txt."""

import os

SUBJECTS = """SUBJECT — pick one
1. [Company]'s [pain] fix?
2. Saw [trigger] at [Company]
3. [Peer] cut [metric] [result]
4. Quick idea for [team]?"""

EMAIL = """EMAIL
Hi [Name] — saw [trigger: hire/launch/funding/post] at [Company], so [pain] is probably costing [team] [metric/time] right now.
We help [role/team] [outcome] with [product: one plain line], without [common hassle]. [Peer], a similar [company type], [result: e.g. cut X by 32% in 6 weeks].
Worth a look? Reply "send" and I'll share the 2-minute breakdown — or pick Tue/Thu for 12 minutes, no deck, and I'll show exactly how it would work for [Company].
— [Your name], [role]"""

FOLLOW_UP = """FOLLOW-UP (day 3)
[Name], floating this up — still open to the 2-minute breakdown for [Company]? Reply "send", "later" (I'll check back next month), or "no" and I'll close the loop."""

FILL_GUIDE = """Fill in 30 seconds: [trigger]=one real event; [pain]=costliest bottleneck; [metric]=its cost; [peer]+[result]=one true proof. Any product: swap brackets, keep shape."""


def build_entry() -> str:
    return "\n\n".join([SUBJECTS, EMAIL, FOLLOW_UP, FILL_GUIDE]) + "\n"


def main() -> None:
    entry = build_entry()
    if not 1 <= len(entry) <= 1000 or not entry.strip():
        raise ValueError(f"entry length {len(entry)} outside gate 1..1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
