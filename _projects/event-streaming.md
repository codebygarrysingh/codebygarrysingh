---
layout: project
order: 6
area: Data infrastructure
title: Event ordering and replay in trading and retail systems
summary: I led a messaging migration for electronic trading and built retail stream-processing services for validation, enrichment, deduplication, and routing.
description: Partition design, message ordering, event-time joins, replay safety, and production data quality in high-volume event systems.
stack: [Java, Scala, Kafka, Kafka Streams, Avro, event-time joins, idempotency]
source_key: stream
notes:
  - /writing/stream-replay/
references:
  - label: Broker delivery semantics and external destinations
    url: https://kafka.apache.org/41/design/design/#message-delivery-semantics
  - label: Idempotent producer configuration
    url: https://kafka.apache.org/41/configuration/producer-configs/#producerconfigs_enable.idempotence
  - label: Keyed table merges and deduplication
    url: https://docs.delta.io/delta-update/#data-deduplication-when-writing-into-delta-tables
---

## Two workloads with different definitions of correctness

I led a messaging migration supporting more than **five million daily trading transactions**. The work included topic design, partitioning, replication, schema management, order lifecycle events, and market data distribution. Some time-sensitive execution flows had a sub-10 ms end-to-end latency requirement. Separately, I built retail integration services handling more than **two million daily events**, with stateful stream processing, reference-data joins, validation, and routing. These were distinct platforms. Ordering was especially important for an order’s lifecycle. The retail pipelines also had to explain which reference data enriched a record.

## Choose the unit of ordering

Ordering becomes a meaningful promise only after naming the key. For a representative order stream, the business order ID keeps related state transitions in one partition. A message offset identifies a location within that partition. A stable event ID identifies a logical operation across deliveries. A business revision distinguishes a genuine correction from a repeat. Keeping these identities separate permits a corrected order to change state while a redelivered revision produces no additional business effect.

An even distribution of random keys improves throughput but can scatter transitions for the same order. A very broad key preserves more local ordering while forcing unrelated work through the same partition. I would inspect per-partition lag and key frequency together before increasing partition count. Existing keyed records may remain in the original partitions while new records follow the updated partition mapping, which matters during a migration.

## When an enrichment changes on replay

Suppose a synthetic inventory movement occurs at **08:58**. A classification change becomes effective at **09:00**. The event arrives at the processing service at **09:03**. A join against the latest classification assigns the new category. A report whose contract is “category at movement time” requires the earlier one, including when the movement is replayed tomorrow.

| Design decision | Consequence |
| --- | --- |
| Join using processing-time state | Simple enrichment whose result depends on what the service knows when it runs. |
| Select the reference version effective at event time | Repeatable historical classification, provided that version is available. |
| Accept a late reference correction | Recompute affected business keys and publish a traceable correction, or retain the originally issued result under an explicit policy. |

For the event-time contract, the enriched row should carry the chosen reference revision. The state store needs history spanning the supported lateness and replay window. An older input past that retention boundary needs a historical source or an explicit unresolved disposition. Substituting today’s value silently changes the meaning of the report.

## Locate the durable boundary

The public producer configures acknowledgements from all in-sync replicas and idempotent sends. Its sibling table writer appends raw inputs and merges downstream rows by configured keys. These components illustrate different boundaries. If an application writes an external balance and stops before it records progress, the same input can be delivered on restart. For an additive balance, the destination must atomically record the applied event with the balance change, or implement an equivalent idempotent operation. A record keyed only by order ID cannot distinguish a legitimate second fill from a duplicate first fill.

## A migration acceptance test

I would feed the same ordered sample into the two paths, including an interrupted write, a delayed reference update, and a correction with a previously seen business key. Compare final business state by key, the number of durable side effects, and the attached reference version. Compare the tail of end-to-end delivery latency separately. End-to-end parity needs both state and delivery measurements.

In the retail integrations, schema checks, field profiling, and validation were associated with a **28% reduction in downstream data errors**. The metric applies to those integration channels. The trading latency requirement and retail data-quality outcome answer different operational questions.
