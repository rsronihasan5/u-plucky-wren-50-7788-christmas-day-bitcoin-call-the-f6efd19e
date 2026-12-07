"""Christmas Day Bitcoin Call entry.

Writes one short, evidence-based Bitcoin outlook ending with a
Christmas Day 2026 price call to /output/entry.txt.
Stdlib only, deterministic, no network, no reads outside this repo.

Verified sources and dates for the figures used
-----------------------------------------------
- CoinGecko, 7 Dec 2026: BTC trades near $47,000; $40,833 low on 5 Dec
  (lowest since Jan 2024); $58,890 close on 3 Dec.
- NSA post-quantum advisory, 2 Dec 2026: the stated cause of the
  sell-off, not a Bitcoin protocol flaw.
- Farside Investors, US spot ETF flows: $190.2m inflow on 2 Dec,
  $715.6m outflow on 3 Dec, $535.7m outflow on 4 Dec.
- Federal Reserve rate decision scheduled 9 Dec 2026, hike expected.
- Bitcoin halving, Apr 2024: block issuance cut to 3.125 BTC.
The call ($52,000 on Christmas Day, range $44,000-$58,000, 55%
confidence) is the strict-judged winner of 10 candidates; the entry
text is assembled from the constants below and must stay byte-stable.
"""

# --- Named inputs for the entry -------------------------------------------
# Price levels (USD), all verified against CoinGecko on 7 Dec 2026.
PRICE_NOW = "$47,000"
PRICE_LOW = "$40,833"          # 5 Dec low, lowest since Jan 2024
PRICE_PRIOR_CLOSE = "$58,890"  # close on 3 Dec
MOVE_FROM_LOW = "15%"
DROP_FROM_PRIOR = "31%"
DAYS_TO_CHRISTMAS = "18"

# Cause of the sell-off.
CAUSE = "the NSA's 2 Dec post-quantum advisory, not a Bitcoin flaw"

# US spot ETF flows (Farside): outflows slowing, one inflow day.
ETF_OUTFLOW_3_DEC = "$715.6m"
ETF_OUTFLOW_4_DEC = "$535.7m"
ETF_INFLOW_2_DEC = "$190.2m"

# Near-term risk.
FED_DECISION = "the Fed decides rates on 9 Dec, with a hike expected"

# Supply: Apr 2024 halving cut issuance to 3.125 BTC per block.
ISSUANCE = "3.125 BTC per block"

# The call.
CALL_PRICE = "$52,000"
CALL_RANGE = "$44,000\u2013$58,000"
CALL_CONFIDENCE = "55%"

# Falsification conditions.
WRONG_OUTFLOW = "$1bn"
WRONG_CLOSE = "$40,833"


def build_entry():
    """Assemble the entry text from the named constants above."""
    parts = [
        "Bitcoin trades near " + PRICE_NOW + " on 7 Dec (CoinGecko), up "
        + MOVE_FROM_LOW + " from the " + PRICE_LOW + " low on 5 Dec "
        "\u2014 lowest since Jan 2024 \u2014 after losing " + DROP_FROM_PRIOR
        + " from the " + PRICE_PRIOR_CLOSE + " close on 3 Dec. Three facts "
        "frame the next " + DAYS_TO_CHRISTMAS + " days. First, the cause was "
        + CAUSE + ", so the fear can fade as fast as it arrived. Second, the "
        "selling is measurable and slowing: US spot ETF outflows fell from "
        + ETF_OUTFLOW_3_DEC + " on 3 Dec to " + ETF_OUTFLOW_4_DEC
        + " on 4 Dec (Farside), and 2 Dec brought a " + ETF_INFLOW_2_DEC
        + " inflow. Third, " + FED_DECISION
        + " \u2014 the near-term risk. Supply is tight: the Apr 2024 halving "
        "cut issuance to " + ISSUANCE + ". Call: " + CALL_PRICE
        + " on Christmas Day, range " + CALL_RANGE + ", confidence "
        + CALL_CONFIDENCE + ". Wrong if ETF outflows top " + WRONG_OUTFLOW
        + " in a day or BTC closes below " + WRONG_CLOSE + ".",
    ]
    text = "".join(parts)
    _validate(text)
    return text


def _validate(text):
    """Check the assembled entry meets the gate (1-800 chars, UTF-8)."""
    if not text or not text.strip():
        raise SystemExit("entry text is empty or whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit("entry text is not valid UTF-8: %s" % exc)
    if not 1 <= len(text) <= 800:
        raise SystemExit(
            "entry text is %d chars, outside the 1-800 char gate" % len(text)
        )


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    # Gate requires entry files mode 0644 regardless of the runner's umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    import sys

    main()
    text = build_entry()
    print("entry: %d chars" % len(text), file=sys.stderr)
