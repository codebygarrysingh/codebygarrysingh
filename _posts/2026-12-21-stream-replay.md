---
layout: "post"
series: "case"
permalink: "/writing/stream-replay/"
date: "2026-12-21"
order: 4
topic: "Distributed systems"
title: "A keyed merge can replay an older trade revision"
description: "A three-event replay shows how a uniqueness check can pass while a keyed merge silently restores an older quantity."
source_key: "stream"
---

I’ve worked on trading and retail streams where a consumer can restart after the destination has committed its write. A common review question is whether replay can produce duplicates. I also check whether replay can restore an *older value* under the correct key. My public table writer offers a small example where those properties diverge.

## Inspect the match and update clauses

The raw writer appends rows and attaches ingestion time and date. In the current-state writer, the first batch goes directly into a newly created table. Subsequent writes construct a merge predicate by joining the configured key comparisons with `AND`. A matched row updates the configured columns, or all columns when no list is supplied. Under the default upsert path, every key match is eligible for an update. There is no revision comparison or source-row reduction inside this method.

That gives the caller two important responsibilities. The initial batch must already have one current row per key, and later batches must have a defined winner when more than one source row refers to the same target. Multiple source rows updating one existing row can make the merge ambiguous. [Merge semantics and source deduplication](https://docs.delta.io/delta-update/)

## Replay three deliveries

Assume a synthetic order has a stable key, a strictly increasing revision, and an absolute quantity. The destination starts empty. Each delivery below arrives in its own batch.

| Delivery | Incoming revision / quantity | Key-only upsert result | Intended current state |
| --- | --- | --- | --- |
| Original | 7 / 80 | 7 / 80 | 7 / 80 |
| Correction | 8 / 95 | 8 / 95 | 8 / 95 |
| Replayed original | 7 / 80 | 7 / 80 | 8 / 95 |

The table still has exactly one row. A uniqueness check passes while the quantity has regressed. Including the revision in the match key would store both revisions, turning this into a history table. A current-state consumer would still need an explicit selection rule.

## Specify what may overwrite

For a current-state projection, I would first reject missing keys and revisions, then validate and reduce each batch before the merge. Equal key and revision with different business payloads is an upstream conflict. Keeping whichever row happened to arrive last hides it. Once the source has one validated revision per key, this merge allows only a newer revision to replace the target.

```sql
MERGE INTO current_orders AS t
USING validated_latest_per_order AS s
ON t.order_id = s.order_id
WHEN MATCHED AND s.revision > t.revision THEN
  UPDATE SET revision = s.revision, quantity = s.quantity
WHEN NOT MATCHED THEN
  INSERT (order_id, revision, quantity)
  VALUES (s.order_id, s.revision, s.quantity)
```

This is a proposed guard for the reference implementation. It assumes absolute quantities and a revision ordered by the source. An additive ledger needs an applied-event identity committed atomically with its effect. A deletion needs a retained revision marker if an older replay could otherwise recreate the row.

## Acceptance criteria

Run the three deliveries in every order and replay each twice. Every final row must be revision 8 with quantity 95. Exercise two source revisions in the *first* batch as well as against an existing target. Finally, inject a conflicting payload at revision 8 and require an observable conflict with no ambiguous state published. These checks cover order independence, bootstrap behavior and conflict handling separately from row uniqueness.
