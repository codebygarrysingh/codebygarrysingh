---
layout: project
order: 4
area: AI research
title: Evaluating agent memory
summary: I ran a controlled pilot to study whether an agent could use earlier experience to choose better evidence in a later investigation.
description: A synthetic research pilot comparing learned guidance, a written runbook, and an agent starting fresh.
notes:
  - label: Does an agent’s memory improve its next decision?
    path: /writing/agent-memory/
---

## Research question

An agent may reach a correct conclusion after several unnecessary steps. If that successful sequence becomes a lesson for future cases, which steps will it repeat?

## Study design

I built a small, read-only experiment using synthetic discrepancies with independently checkable explanations. I compared an agent starting fresh, the same agent following a written runbook, and one guided by a lesson derived from earlier traces. The evaluation recorded the diagnosis, its supporting evidence, the evidence requests, and model usage.

## Finding and limitation

All three approaches reached the expected conclusions on the small holdout. The learned guidance also reproduced an unnecessary read of a stale source and consumed more input tokens than the baseline. Evaluating the final verdict alone would have missed that difference.

This result identified a failure mode to test in a larger study. The sample was too small to estimate how often it occurs across other incident types.
