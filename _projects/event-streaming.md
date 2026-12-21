---
layout: project
order: 3
selected: true
area: Data infrastructure
title: Real-time event processing
summary: I designed event streams and enrichment services for trading and retail workloads, with particular attention to ordering, replay, and downstream data quality.
description: Architecture and operational considerations for high-volume event-driven platforms.
source_key: stream
notes:
  - label: Where duplicate events survive a retry
    path: /writing/stream-replay/
---

## Operating context

A trading platform must preserve the sequence of events for an order. A retail integration platform must link events from different sources to the right reference data. Both workloads need predictable behavior when a consumer stops midway through processing a batch.

## My contribution

On trading systems, I worked on market data distribution, order handling, and the migration between messaging platforms. I designed topic and partition strategies and configured idempotent production for retryable sends. On retail systems, I built stream processing services for validation, enrichment, deduplication, and routing.

## Operational lesson

A producer can prevent a duplicate send while a downstream service still applies a write twice. The important boundary is where the destination commits a change and the consumer records its progress. I review event identity, business revisions, and destination behavior together when assessing replay safety.

The public repository documents a versioned destination for streaming data. The linked note examines the failure window at a consumer’s write boundary.
