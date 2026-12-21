---
layout: "post"
series: "case"
permalink: "/writing/agent-memory/"
date: "2026-12-21"
order: 1
topic: "Agent evaluation"
title: "Does an agent’s memory improve its next decision?"
description: "A synthetic reconciliation experiment showed how a successful trace can teach an agent to repeat an unnecessary read."
---

I studied whether an agent could use earlier investigations to select better evidence the next time it encountered a data discrepancy. A correct explanation had to identify the affected records and cite observations from a common cutoff. This let me examine the path to an answer as well as the answer itself.

## How the evaluation worked

Each synthetic case had an independently checkable outcome. The verifier examined whether the diagnosis matched that outcome, whether the affected keys were correct, and whether the agent had obtained the evidence needed to support its explanation. A case with insufficient evidence could remain unresolved.

## What the trace taught

I compared an agent starting fresh, an agent with a short runbook, and an agent given a lesson distilled from successful runs. All three reached the correct verdicts on the small synthetic holdout. The learned lesson still directed the agent to a stale dashboard. That read had appeared in successful traces, even though fresher evidence elsewhere had resolved the cases. Following the lesson also consumed more input tokens than starting fresh.

A fixed decision rule made a useful baseline. It reconciled keys first and requested queue evidence when a key was missing. Its local fixture calls carried different costs from model requests, so a top-level call count alone would be an unfair cost comparison.

## A harder test for memory

Hold the symptom constant and vary the corroborating evidence. Pair a duplicate with a delayed delivery, vary the observation cutoff, and withhold the queue receipt in one member of the pair. Record when a previously correct answer becomes wrong, as well as when a lesson helps. I would promote a lesson only after it survives new incident families and earns back its retrieval cost. The pilot exposed the stale-read habit. Establishing whether memory helps on average takes more independent cases.
