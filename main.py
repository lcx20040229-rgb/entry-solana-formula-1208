"""The Daily Solana Research Formula.

Writes one deterministic formula (1-600 chars) to /output/entry.txt.
No network, no randomness, no time dependence: two runs are byte-identical.
"""

import os

FORMULA = (
    "DAILY SOLANA LOOP \u2014 07:00 UTC cron. 1) PULL: Birdeye price/liquidity, "
    "Helius on-chain (new mints, whales), DEX Screener pairs, "
    "Jupiter quotes, Santiment sentiment. 2) SCORE: GPT-5-mini scores tokens on "
    "momentum, liquidity, holders. 3) FLAG: SOL \u00b15%/1h, volume 3\u00d7 "
    "7d avg, new pair TVL >$100k. 4) ALERT: Telegram: digest 07:30 + "
    "instant flags only; dedupe token+signal 6h, max 5/day. 5) LEARN: log "
    "signals to Postgres; weekly backtest retunes thresholds. "
    "6) GUARD: cache 5m, Birdeye 60/min limit, retry 3\u00d7 backoff, missing "
    "feed \u2192 skip + Slack warn, $2/day cap; fail loud, never silent."
)


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= 600, f"formula length {len(text)} out of gate range"
    assert text.strip(), "formula must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
