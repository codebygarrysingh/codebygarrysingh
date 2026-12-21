---
layout: "post"
series: "case"
permalink: "/writing/risk-snapshots/"
date: "2026-12-21"
order: 3
featured: true
topic: "Market risk"
title: "Reproducing a market risk report"
description: "Pin positions, valuations, reference data, and scenarios so a late correction can be explained and replayed."
source_key: "stream"
---

I’ve worked on distributed platforms that calculate exposures, stress results, and P&L from positions and market data. When two reports disagree, the difficult part is often identifying which versions met at a join. A report date alone cannot answer that question.

## Give the run an input manifest

For a reproducible calculation, record the position snapshot, valuation cutoff, market-data version, reference-data version, scenario definition, and calculation version together. A rerun should resolve those identifiers before starting its workers. Reading a table’s latest version independently in each task allows a correction to enter half the partitions.

Consider a synthetic linear position of 200 units. A price move from 50 to 51 explains +200 of market P&L at the original quantity. If a late booking changes the end position to 220, the end values differ by 1,220. That includes 20 newly booked units valued at 51. Reporting the entire change as market P&L would misclassify 1,020 of position movement. A real attribution also needs a convention for trade timing, cash flows, fees, and nonlinear effects.

## Find the first divergence

1. Compare the manifest and calculation version.
2. Reconcile position keys and quantities before comparing valuations.
3. Compare contributions at a grain where each row has a stable identity.
4. Roll those differences into portfolio totals, keeping an explicit residual.

Portfolio-level totals can agree while offsetting instrument errors cancel. Compare key sets and contributions as well as aggregates.

## Publish a coherent correction

When one input changes, produce a new run with its own manifest. Compute the affected partitions, reconcile them with the unchanged ones, and publish a single completed result. A consumer should be able to open the original and corrected reports side by side. The linked table writer illustrates versioned storage and historical reads, one component of that design.
