---
layout: project
order: 1
area: Capital markets
title: Distributed market risk reporting
summary: I built streaming data pipelines, risk calculation jobs, and warehouse models for a platform processing more than 10 million position metrics a day.
description: Snapshot-consistent market risk reporting, scenario aggregation, distributed batch execution, and historical replay.
stack: [Scala, Java, Python, Spark Structured Streaming, Delta Lake, SQL, value at risk, stress testing]
source_key: stream
notes:
  - /writing/risk-snapshots/
references:
  - label: Table snapshots and historical reads
    url: https://docs.delta.io/delta-batch/#query-an-older-snapshot-of-a-table-time-travel
---

## The question behind a changed risk number

A risk manager opens yesterday’s report and asks why a portfolio looks different after an overnight rerun. A late booking, a revised market price, and a change to the scenario set can each produce a plausible explanation. A single portfolio total cannot distinguish them. The platform I worked on served value at risk (VaR), P&L attribution, liquidity exposures, and stress results. More than ten million position metrics passed through it daily. That volume describes position measures, which can include many observations for a single trade.

## From positions to a reportable result

I designed the lakehouse pipelines for positions and market data using Scala and Spark Structured Streaming. Versioned tables and columnar storage supported historical reads and efficient scans. I built Python and Java calculation jobs with configurable schedules and parallel execution. For report consumers, I designed warehouse models, materialized views, and precomputed aggregates. Data contracts, SQL checks, and lineage gave the operations team a way to narrow an exception to a dataset and processing stage.

The choice of grain changes at each stage.

| Stage | What one record represents | What must survive downstream |
| --- | --- | --- |
| Position and valuation | A position valued for a particular cutoff and currency | Position identity, quantity, valuation basis, and source revision |
| Scenario calculation | One position’s loss under one scenario in a given run | Scenario identity, signed contribution, and input versions |
| Report | An approved portfolio measure for that run | Aggregation definition, scope, and a path back to the contributions |

A representative run manifest pins the holdings, prices, reference data, scenario set, and calculation version together. A table transaction gives readers a coherent snapshot of that table. The application still needs to choose compatible versions across tables. The public code linked below shows how the storage component selects a table version. The manifest and scenario example explain the larger reporting design.

## A failure that clean totals can hide

Consider two books exposed to the same two stress scenarios. The figures below are synthetic losses in a common unit. A negative value is a gain.

| Stress scenario | Book A | Book B | Portfolio loss |
| --- | ---: | ---: | ---: |
| Rates rise | 8 | −4 | 4 |
| Rates fall | −3 | 7 | 4 |

Taking each book’s worst loss and adding them gives 15. The portfolio loses 4 in either scenario. The difference comes from combining outcomes that cannot happen in the same scenario. For historical-scenario VaR, the same ordering matters. Sum signed contributions by scenario across the portfolio, then take the specified quantile of the portfolio loss distribution.

A missing book contribution changes the interpretation again. An absent observation could be a failed valuation. Filling it with zero silently asserts that the book was unaffected. A useful completeness check compares observed position–scenario keys with the expected valuation scope before certifying the aggregate.

## What I would reconcile on a rerun

First compare the input manifests. If the position snapshot alone changed, align original and corrected positions by business key, identify new and removed positions, and compare their scenario contributions. If the inputs match, compare calculation versions and intermediate results at the same grain. Only after those checks would I investigate warehouse refreshes or report filters.

For a release test, repeat a frozen run with a different partition count. Verify identical key sets and reconcile numeric values within a documented tolerance for the instrument and currency. A global sum can pass while equal and opposite book errors cancel. A historical replay also depends on physical retention of the referenced data files. Choose a retention window that covers the period in which a report must be reproducible.

## Delivered outcomes

The reporting changes improved downstream BI reporting performance by **50%**. Configurable scheduling and parallel risk calculation reduced **end-to-end batch processing time by 40%**.
