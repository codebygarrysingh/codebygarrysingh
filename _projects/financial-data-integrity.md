---
layout: project
order: 5
feature_order: 3
area: Financial data engineering
title: Financial data quality and integrity controls
summary: I built data contracts, validation rules, and lineage checks for financial data pipelines. They helped reporting teams distinguish a missing input from a genuine change in a portfolio.
home_excerpt: Position-level reconciliation, missing-data detection, and lineage for investigating breaks in financial reporting.
description: Detecting duplicates, missing valuations, and offsetting reconciliation breaks at the reporting grain.
---
## Integrity at the reporting grain

A pipeline can finish on time and still produce an incorrect risk report. A repeated position, an absent valuation, and a late correction can each leave the total row count unchanged. My work included schema and field validation, statistical monitoring, and custom reconciliation checks across financial data products. I connected the results to data lineage so that an exception could be followed back to its input.

A useful contract for a position valuation names the book, position, valuation cutoff, currency, and revision. The producer and consumer must also agree on the unit. An amount reported in thousands will pass a numeric type check when a downstream report expects whole units. Historical range checks may flag the jump, but the contract and the input version explain it.

## A portfolio that balances despite two errors

Consider two illustrative books, each with one expected position. The published total is 100 in both the source and the report.

| Book | Source value | Report value | Report minus source |
| --- | ---: | ---: | ---: |
| A | 60 | 70 | +10 |
| B | 40 | 30 | −10 |

A signed portfolio reconciliation returns zero. At book level there are two breaks, and the sum of their absolute differences is 20. Before comparing values I would check that the expected keys exist on both sides and occur only once at the chosen grain. Otherwise a missing row can disappear in an inner join, or a repeated row can multiply the comparison itself. Currency, unit, cutoff, and revision must match before any numeric tolerance has meaning.

## From alert to resolution

I distinguish a rule failure from a change worth investigating. A missing required identifier fails its contract. A large move in exposure may be economically valid. For the latter, a reviewer needs the holdings, prices, input versions, and affected books. A single anomaly score gives too little information to decide whether to correct a source, rerun a stage, or accept the move.

On one enterprise data platform, the quality framework and lineage work reduced recorded data-quality incidents by **35%**. That figure describes the operational outcome for that platform. The two-book example illustrates a control and uses synthetic values.
