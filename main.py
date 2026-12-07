#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

The contest asks for a short English analysis of Bitcoin that ends with
one price call for Christmas Day 2026: a headline price, a range, and a
stated confidence, built from concrete, checkable drivers, with the
assumptions and the events that would prove the call wrong. The gate
seals entry.txt at 1 to 800 characters.

The call is grounded in prices checked on 2026-12-07, the day this was
written: BTC traded near $48,000 (Binance $47,925 at 07:55 UTC, a
multi-venue composite near $48,038), up about 9% in 24 hours but still
down roughly 21% over seven days. The week before was a washout: BTC
fell to a $40,832 low on Dec 5 (after touching $42,000 on Dec 4) after
a $1.56B round of 24-hour futures liquidations, and U.S. spot ETFs lost
a record $6.2B in November plus $1.8B in the week to Dec 4 (IBIT alone
$1.54B that week), with one $190M inflow day on Dec 2 showing buyers
step in near $43,000.

The call is a partial recovery, not a V back to $60,000: the ETF
bleeding and year-end tax-loss selling cap the upside into Christmas,
while cleared leverage (perp funding slightly negative) and halving
supply (450 new BTC a day since April 2024) plus falling exchange
balances limit the downside. Headline $52,000, range $44,000-$58,000,
55% confidence. The falsifiers are stated in the text itself.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 718 characters, inside the 1-800 gate. One headline price
# ($52,000), one range ($44,000-$58,000), one confidence (55%), and
# the two conditions that would prove it wrong. Every figure in it is
# a real, dated market fact from 2026-12-07 or the week before.
ENTRY = (
    "Bitcoin trades near $48,000 on Dec 7, rebounding from a $40,832 low "
    "on Dec 5 after a $1.56B liquidation flush. The damage is real: U.S. "
    "spot ETFs lost a record $6.2B in November and $1.8B more in the week "
    "to Dec 4, IBIT alone shedding $1.54B. But the washout cleared "
    "leverage, perp funding is slightly negative, and the $190M inflow on "
    "Dec 2 shows buyers step in near $43,000. New supply is just 450 BTC "
    "a day since the April 2024 halving. Into Christmas, year-end "
    "tax-loss selling and thin holiday liquidity cap the upside, while "
    "falling exchange balances limit supply. Call: $52,000 on Christmas "
    "Day, range $44,000-$58,000, 55% confidence. Wrong if ETF outflows "
    "resume above $300M a day, or BTC closes below $43,000."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, gate is 1-800"
    assert ENTRY.strip(), "entry must not be only white space"
    assert not ENTRY.endswith("\n"), "entry must have no trailing newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the file holds exactly the entry, byte for
    # byte, so a partial write can never slip through silently.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
    print(f"wrote entry.txt ({len(ENTRY)} characters)")
