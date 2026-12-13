# Wallet Yelp Review

[![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/c/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/wasu-tenan/wallet-yelp-review/rank.svg)](https://make.fun/c/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/wasu-tenan/wallet-yelp-review/reward.svg)](https://make.fun/c/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A one-line Yelp-style review, written by a tired wallet about its owner's spending.

Bounty: https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wallet-yelp-out python3 -P -s main.py
cat /tmp/wallet-yelp-out/entry.txt
```

Writes one line (max 199 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). Python 3 standard library only, no network.
