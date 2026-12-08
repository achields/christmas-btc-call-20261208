"""Christmas Day Bitcoin Call entry.

Writes the forecast text to /output/entry.txt (gate: UTF-8, 1-800 chars).
"""

from pathlib import Path
import os

ENTRY = """Bitcoin trades near $47,100 on 8 Dec 2026 (CoinGlass), up 18% from Saturday's $40,864 low, the lowest since Jan 2024, but still down 21% on the week, 37% on the month and 63% below the $126,210 peak of 6 Oct 2025. The crash flushed leverage; the bounce shows buyers still defend $41k–$46k. Into Christmas, three drivers matter: the Fed's December decision and thin year-end liquidity; whether ETF flows stabilise after the sell-off; and the quantum-resistance upgrade backed by BlackRock, Coinbase and Fidelity, which removes a tail risk. Thin holiday liquidity cuts both ways: a relief rally can run fast, but failing $50k invites another leg down. Call: $52,000 on Christmas Day 2026, range $44,000–$58,000, confidence 55%. Wrong if BTC closes below $41,000 or the Fed turns hawkish."""

def main() -> None:
    # Gate: the entry must be UTF-8, 1-800 chars. Fail loudly instead of
    # silently writing an entry the scorer would reject.
    n = len(ENTRY)
    if not 1 <= n <= 800:
        raise SystemExit(f"entry is {n} chars, outside the 1-800 gate")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({n} chars)")

if __name__ == "__main__":
    main()
