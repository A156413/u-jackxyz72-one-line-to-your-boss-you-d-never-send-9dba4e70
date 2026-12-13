"""One line to your boss you'd never send.

The joke needs two receipts, not a generic complaint about management:
the all-hands where the boss took credit for the fix, and the 2:07 a.m.
ping about a file already named final_v7_REAL. Put together, they force
the boss to choose between the public persona (visionary leader) and
the private behaviour (helpless toddler) -- which is exactly why this
line stays unsent.

Run: python3 main.py
"""

LINE = (
    "You took credit for my fix in the all-hands, then pinged me at "
    "2:07 a.m. about 'final_v7_REAL' — please pick one: visionary "
    "leader or helpless toddler."
)


def main() -> None:
    # Self-checks: one line, within the 200-character limit, and carrying
    # the specific moments that make it land.
    assert "\n" not in LINE, "must be a single line"
    assert len(LINE) <= 200, f"over limit: {len(LINE)} chars"
    for receipt in ("all-hands", "2:07 a.m.", "final_v7_REAL"):
        assert receipt in LINE, f"missing specific moment: {receipt}"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
