#!/usr/bin/env python3
"""One line to my past self, moments before that trade.

The program prints exactly one line: the warning that would have
stopped the trade. The harness captures stdout as the entry text.
"""

LINE = (
    "Past me: when BTC hits $69,000 and your cousin calls it "
    "'guaranteed,' close the app\u2014you are the exit liquidity."
)

# One line, no trailing whitespace: the gate counts 1-280 characters.
print(LINE.strip())
