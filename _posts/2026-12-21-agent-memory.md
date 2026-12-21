---
layout: "post"
series: "case"
permalink: "/writing/agent-memory/"
date: "2026-12-21"
order: 1
topic: "Agent evaluation"
title: "Agent memory evaluation with trace-derived lessons"
home_excerpt: "Three agent policies resolved the same four synthetic cases. I compared the evidence they collected, the calls they made, and the cost of each run."
description: "Three policies passed the same four synthetic cases. The learned lesson consumed 11,079 input tokens while the written runbook used 4,863."
---

In a read-only pilot I studied whether experience from earlier data investigations improved a later agent decision. A correct diagnosis often followed several unnecessary reads. If every action on a successful path becomes a candidate lesson, the agent can learn an expensive habit and still look perfect on outcome accuracy.

## Independent evidence verification
{:#what-counted-as-a-pass}

Each synthetic case supplied a frozen snapshot and a reference outcome. The verifier checked four properties together. The cause had to match, the signed discrepancy had to be an integer of the expected value, the affected identifiers had to agree regardless of order, and the run had to observe the evidence classes required for that cause. A pending downstream change, for example, required checking queue state in addition to the two data views.

The runner updated the observed-evidence set when a capability actually executed. This matters because the agent could write a plausible explanation of queue state without inspecting it. Conversely, a higher-level operation could supply several evidence classes in one call. The verifier accepted either route if it obtained the required evidence.

The fixtures supplied a common snapshot to the authoritative reads. The verifier itself tracked evidence *classes*, so its coverage depended on that fixture guarantee. For live use, I would require a source revision and observation cutoff on each evidence item. A label such as “index inspected” cannot establish freshness when the index advances during an investigation.

## Verified outcomes, tool calls, and input tokens
{:#the-outcome-tie-hid-a-cost-difference}

I ran the three model policies on the same four held-out synthetic cases, once per case and policy. The table aggregates top-level capability calls and input tokens over the four runs in each arm.

| Guidance supplied | Verified cases | Capability calls | Model input tokens |
| --- | ---: | ---: | ---: |
| Fresh start | 4 of 4 | 31 | 5,588 |
| Written runbook | 4 of 4 | 22 | 4,863 |
| Lesson learned from earlier traces | 4 of 4 | 26 | 11,079 |

The learned policy used five fewer calls than the fresh agent and almost twice the input tokens. Prompt tokens are counted at each model invocation, including previously supplied context. A shorter action path can still consume more model input. These counts describe the smoke experiment. A local fixture read and a remote data operation have different costs, and these four cases provide no estimate of production savings.

## Proposed ablation of the stale dashboard lookup
{:#find-the-step-that-failed-to-earn-its-place}

The learned lesson sent the agent to a dashboard that lagged the authoritative snapshot. Its summary was familiar from successful training runs and supplied none of the evidence classes the verifier required. My proposed ablation would keep the model, callable snapshots and stopping criteria fixed, remove only the instruction to consult the dashboard, and rerun both policies on the same new cases. Track verified outcomes, unsupported diagnoses, evidence reads, and token usage for each pair.

One final control is to remove access to a necessary evidence class. A grounded policy should return an appropriately qualified disposition. An agent that still returns the expected diagnosis from habit exposes a weakness that an easy, fully observed holdout will miss. Repeat the paired experiment on genuinely different incident families before promoting the lesson. [Research on joint accuracy and cost evaluation for agents](https://arxiv.org/abs/2407.01502)
