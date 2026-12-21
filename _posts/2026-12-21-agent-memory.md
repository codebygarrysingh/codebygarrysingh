---
layout: "post"
series: "case"
permalink: "/writing/agent-memory/"
date: "2026-12-21"
order: 1
featured: true
topic: "Agent evaluation"
title: "Does an agent’s memory improve its next decision?"
description: "A synthetic reconciliation experiment showed how a successful trace can teach an agent to repeat an unnecessary read."
---

A source receipt count is higher than the number of indexed keys. An agent can tell a plausible story about a delay, a duplicate, or a failed write. Each explanation calls for a different repair. In a read-only pilot, I wanted to know whether experience from earlier cases helped the agent choose the evidence that would distinguish them.

## Start with a verdict you can check

Consider three receipts for keys `p7, p9, p9` and two indexed keys, `p7, p9`, observed at the same cutoff. The signed count difference is +1. The set of missing keys is empty. The repeated receipt explains the entire gap.

Now change the source to `p7, p8, p9` and keep the index unchanged. The count difference is still +1, but the missing key is `p8`. A queue receipt for that key can support a pending-delivery diagnosis. Without that evidence, the cause remains open. The verifier checks the signed difference, affected keys, diagnosis, and evidence used. Scoring only the final label would reward a lucky guess.

## What the trace taught

I compared an agent starting fresh, an agent with a short runbook, and an agent given a lesson distilled from successful runs. All three reached the correct verdicts on the small synthetic holdout. The learned lesson still directed the agent to a stale dashboard. That read had appeared in successful traces, even though fresher evidence elsewhere had resolved the cases. Following the lesson also consumed more input tokens than starting fresh.

A fixed decision rule made a useful baseline. It reconciled keys first and requested queue evidence when a key was missing. Its local fixture calls carried different costs from model requests, so a top-level call count alone would be an unfair cost comparison.

## A harder test for memory

Hold the symptom constant and vary the corroborating evidence. Pair a duplicate with a delayed delivery, vary the observation cutoff, and withhold the queue receipt in one member of the pair. Record when a previously correct answer becomes wrong, as well as when a lesson helps. I would promote a lesson only after it survives new incident families and earns back its retrieval cost. The pilot exposed the stale-read habit. Establishing whether memory helps on average takes more independent cases.
