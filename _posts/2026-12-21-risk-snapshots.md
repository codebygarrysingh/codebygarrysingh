---
layout: "post"
series: "case"
permalink: "/writing/risk-snapshots/"
date: "2026-12-21"
order: 3
topic: "Market risk"
title: "Why did yesterday’s risk number change?"
home_excerpt: "Two people can agree on what a position was worth yesterday and today, yet disagree on why it changed. I worked through one position to see where their answers part ways."
description: "Separate price, currency, and position effects, then use a pinned input manifest to find where two report runs diverged."
source_key: "stream"
---

I built distributed pipelines that brought positions and valuations into market risk and P&L reporting. When two runs disagreed, a portfolio total rarely identified the faulty stage. My first diagnostic question was which positions, prices and reference data entered each calculation. Two jobs can share a reporting date while reading different input revisions.

## Put an attribution convention on paper

Consider one illustrative cash position in a foreign currency. Define the exchange rate as units of reporting currency per unit of local currency. Ignore fees and cash flows. Let quantity move from 100 to 108, local price from 20 to 21, and the exchange rate from 0.75 to 0.80. Opening value is 1,500. Closing value is 1,814.40.

I can reconcile the change in marked value by updating price first, then FX, then quantity.

| Step | Incremental change in reporting currency |
| --- | ---: |
| Price change at opening quantity and FX | 100 × (21 − 20) × 0.75 = 75.00 |
| FX change at opening quantity and closing price | 100 × 21 × (0.80 − 0.75) = 105.00 |
| Quantity change valued at closing price and FX | (108 − 100) × 21 × 0.80 = 134.40 |
| Total change in marked value | 314.40 |

The last row before the total is the value of position movement. Economic trading P&L would also require trade cash flows and a timing convention. A useful diagnostic is to switch the first two steps. FX then contributes 100 and price contributes 80. The total stays fixed, but five units of cross-effect move between buckets. Two implementations can agree on every valuation and still disagree about the explanation. Version the attribution convention alongside the pricing logic.

## Freeze the inputs before distributing the work

A run manifest identifies the report cutoff, position version, price version, FX version, reference-data version and calculation version. A stress run also needs a scenario definition and its version. Resolve each input once and distribute these identifiers to partitions. The public table writer’s `time_travel_read` accepts a table version or timestamp. Explicit versions are convenient when independent input tables commit at different times.

The manifest must point to snapshots that remain readable throughout the replay horizon. The writer exposes a vacuum operation with a default retention argument of 168 hours. If historical files are removed, keeping a version number in an audit table cannot bring their contents back. Align archival policy with the actual restatement requirement. [Historical table reads and retention](https://docs.delta.io/delta-batch/)

## Reconcile the lowest useful grain

For a correction, align rows by reporting date, instrument, book and any lot or scenario dimension required for uniqueness. Reject duplicate rows at that grain before comparing values. Perform a full outer join so new and removed positions remain visible. For each matched position, compute the difference in marked value and the residual after the agreed bridge. Record the rounding policy before rolling up to the reporting currency.

As a negative control, introduce two artificial residuals of +10 and −10 in different positions. Their portfolio sum is zero. The maximum absolute position residual is 10 and the sum of absolute residuals is 20. Checking both the individual tolerance breaches and the aggregate catches an error the published total alone would conceal. This bridge is deliberately linear. Options and other nonlinear instruments need the platform’s revaluation and sensitivity conventions.
