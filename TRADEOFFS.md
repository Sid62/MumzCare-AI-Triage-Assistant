# Tradeoffs

## Why this problem?

Customer support triage is practical and high-impact.

It combines:
- classification
- confidence estimation
- multilingual handling

## Alternatives considered

- Product recommendation agent
- Product description generator

## Why not choose them?

Customer triage better demonstrates structured AI workflows.

## Tradeoffs made

- Used API instead of local model for speed
- Used SQLite instead of PostgreSQL
- Limited test dataset

## Future improvements

- Human feedback loop
- Better confidence calibration
- Analytics dashboard
- Ticket routing integration