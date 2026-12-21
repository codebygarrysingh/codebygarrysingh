---
layout: project
order: 2
area: Corporate treasury
title: Liquidity reporting and general-ledger reconciliation
summary: I worked on corporate treasury systems for liquidity calculations and regulatory reporting, including liquidity coverage ratio calculations, FR 2052a reporting, and reconciliation to the general ledger.
description: Reporting perimeter, maturity classification, and ledger reconciliation in corporate treasury systems.
---
## A ledger balance and a liquidity view answer different questions

The general ledger records the amount booked to an account at a cutoff. A liquidity report also needs to know when a cash flow is due, which currency it settles in, which reporting perimeter includes it, and how the product is classified. A balance can tie to the ledger even when its maturity classification sends it to the wrong reporting bucket. My work included parallel processing for treasury reports, liquidity risk calculations, and automated reconciliation checks.

For the liquidity coverage ratio, the calculation relates the stock of eligible high-quality liquid assets to stressed net cash outflows over a 30-day horizon. FR 2052a reporting calls for detailed liquidity information across products and maturities. A single aggregate ratio cannot serve both reporting needs. The underlying product or cash-flow record must retain the attributes needed for each view.

## A maturity correction with no balance movement

Suppose a synthetic cash outflow of 12 million moves from day 31 to day 29 after a contractual date correction. Its currency, principal, and ledger account are unchanged. A control that compares only the total principal sees zero difference. A maturity reconciliation shows 12 million leaving one bucket and entering another.

The next question is how much of that movement affects the reported liquidity measure. That depends on the product treatment, applicable assumptions, and reporting perimeter. I would trace the corrected contractual date through classification and calculation before attributing the full 12 million to a change in stressed net outflows.

## Reproducing a submitted view

For a representative reporting run, I would preserve the source cutoff, classification rules, exchange-rate set, and submission version. First reconcile balances within the same currency and perimeter. Then compare the allocation by product and maturity and identify the records that changed buckets. These two checks give the reviewer a way to distinguish a changed balance from a changed treatment.

A late correction should have a traceable relationship to the original run. Keeping both results allows treasury to explain what was known at submission time and what the corrected inputs would produce today.
