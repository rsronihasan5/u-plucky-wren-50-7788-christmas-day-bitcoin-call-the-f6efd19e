"""Christmas Day Bitcoin Call entry.

Writes one short, evidence-based Bitcoin outlook ending with a
Christmas Day 2026 price call to /output/entry.txt.
Stdlib only, deterministic, no network, no reads outside this repo.
"""

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec (CoinGecko), up 15% from the "
    "$40,833 low on 5 Dec \u2014 lowest since Jan 2024 \u2014 after losing "
    "31% from the $58,890 close on 3 Dec. Three facts frame the next 18 "
    "days. First, the cause was the NSA's 2 Dec post-quantum advisory, "
    "not a Bitcoin flaw, so the fear can fade as fast as it arrived. "
    "Second, the selling is measurable and slowing: US spot ETF outflows "
    "fell from $715.6m on 3 Dec to $535.7m on 4 Dec (Farside), and 2 Dec "
    "brought a $190.2m inflow. Third, the Fed decides rates on 9 Dec, "
    "with a hike expected \u2014 the near-term risk. Supply is tight: the "
    "Apr 2024 halving cut issuance to 3.125 BTC per block. Call: $52,000 "
    "on Christmas Day, range $44,000\u2013$58,000, confidence 55%. Wrong "
    "if ETF outflows top $1bn in a day or BTC closes below $40,833."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
