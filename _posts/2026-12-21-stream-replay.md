---
layout: "post"
series: "case"
permalink: "/writing/stream-replay/"
date: "2026-12-21"
order: 4
topic: "Distributed systems"
title: "Where duplicate events survive a retry"
description: "Trace a crash between a durable write and an acknowledgement, then design the replay and correction paths."
source_key: "stream"
---

A consumer commits a batch to its destination. Before it records its input offset, the process stops. On restart the broker delivers that batch again. The first write succeeded, and the retry is also a valid delivery. This gap matters whenever the offset and the destination live in separate transaction domains.

## Identify what repeated

In an event-driven pipeline I distinguish a delivery attempt, a business event, and a new version of the business record. A message offset locates a delivery within a partition. A stable event identifier lets a destination recognize the same logical operation after replay. A business key may legitimately have many events, including corrections.

For a synthetic example, replaying order `q4`, revision 8, leaves its quantity unchanged. A later revision 9 may set a different quantity. Deduplicating on the order key alone discards the correction. Blindly overwriting on arrival lets a delayed revision 8 undo it.

## Set the write boundary

For a materialized current-state table, reduce each incoming batch to an unambiguous winner per key and condition the merge on the stored revision. Equal revisions with different payloads need investigation. Keep raw receipts so a reviewer can see both. An additive destination such as a balance requires an applied-event ledger or an equivalent atomic idempotency guard. A revision check on a separate table cannot protect a balance update that commits independently.

## Exercise the actual failure window

Replay a batch after the sink commit and before the offset commit. Deliver two revisions in reverse order. Send the same event from a different partition. Check the final value, the number of durable effects, and the retained input trace in each case. The linked writer provides an example of raw appends and keyed merges. Its key-match logic is a useful starting point for inspecting which ordering guarantees a particular application still needs.
