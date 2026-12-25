# TTS Cost & Quota Worksheet

Fill one column per candidate plan. Every price and quota figure comes from
the vendor's official pricing page on the check date written below — never
from memory, a review, or a forum post. Prices and quotas change; a
worksheet without a check date is already stale.

## Inputs (measure, do not guess)

| Input | Your number | How to get it |
|---|---|---|
| Typical script length (characters) | | Count 3 recent scripts, average |
| Typical script length (words) | | Same scripts |
| Finished audio length per video (minutes) | | Time 3 recent videos |
| Videos published per month | | Your real cadence, bad weeks included |
| Retake factor | | Start at 1.5–2x; replace with your log data |
| Alignment / subtitle step cost per video | | Tool fee or your time, priced |

Effective usage per video = script length × retake factor.
Monthly usage = effective usage × videos per month.

## Candidate plans

| Field | Plan A | Plan B | Plan C |
|---|---|---|---|
| Tool and plan name | | | |
| Check date | | | |
| Official pricing URL | | | |
| Monthly price (currency) | | | |
| Included quota and unit (chars / words / minutes / credits) | | | |
| Counting method (spaces, punctuation, markup counted?) | | | |
| Max characters per request | | | |
| Quota reset: monthly / rollover / expiry | | | |
| Overage or top-up price per unit | | | |
| Commercial / monetized rights on this tier (Y/N, clause) | | | |
| Rights differ between subscription and top-up quota? | | | |
| Published audio survives cancellation? (Y/N, clause) | | | |

## Calculations

For each plan:

1. Monthly usage in the plan's unit:
   effective usage per video × videos per month = ______
2. Fits inside included quota? If not, overage units = ______
3. Monthly cost = plan price + (overage units × overage price)
   + alignment cost per video × videos per month = ______
4. **Cost per finished video** = monthly cost ÷ videos per month = ______
5. Cost per month in a zero-revenue month = ______ (same number;
   write it anyway — this is the number that must be survivable)
6. Headroom: quota left after a normal month = ______
   (Negative headroom means the fallback plan will be used regularly;
   price that honestly instead of treating it as an emergency.)

## Open-source / self-hosted column

| Field | Your number |
|---|---|
| Generation time per finished video on your hardware | |
| Your hourly rate for setup and pronunciation fixes | |
| Storage and backup cost for weights and audio | |
| Monthly time cost (generation + fixes) × videos | |
| Cost per finished video (time priced in) | |

## Decision notes

- Cheapest plan that passes all four license layers:
- Plan rejected on license grounds despite price:
- Quota alarm level and check day each cycle:
- Fallback stack if quota runs out mid-month:
- Re-price date (before renewal, before monetization milestone):
