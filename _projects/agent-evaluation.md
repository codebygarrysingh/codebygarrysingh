---
layout: project
order: 4
area: AI research
title: Evaluating agent memory
summary: I built a read-only synthetic pilot to find out whether lessons distilled from successful runs helped a data agent choose its next source of evidence.
description: Paired agent evaluation, independent verification, trace distillation, evidence sufficiency, and measured inference cost.
stack: [Python, LLM evaluation, tool selection, trace distillation, offline evaluation]
source_key: tracking
notes:
  - /writing/agent-memory/
references:
  - label: Evaluating agent outcomes and cost
    url: https://arxiv.org/abs/2407.01502
  - label: Evaluating tool-using agents against final state
    url: https://arxiv.org/abs/2406.12045
---

## What does a successful trace actually teach?

I wanted to learn whether a data agent could use earlier investigations to choose better evidence. A successful trace contains everything the agent happened to consult. It can contain a stale lookup, an expensive detour, and the decisive observation in the same sequence. Distilling that sequence into a reusable instruction risks preserving all three.

I built a read-only experiment around synthetic discrepancies between a source collection and a downstream index. The model made real tool-selection decisions. The capabilities returned frozen fixture data, which let another policy investigate the same state. A production incident would bring changing data, variable service latency, and access constraints outside the scope of this pilot.

## Define success independently of the agent

The verifier compared the proposed diagnosis, signed difference, affected record keys, and acquired evidence with the expected resolution. It accepted an inconclusive disposition on cases where an explanation could not be established. This distinguishes solving a case from giving a confident explanation that happens to match one number.

The distinction between **acquired** and **used** evidence matters. The verifier can establish that an appropriate observation was available to the agent. It cannot establish that the observation caused the model’s decision. To test dependence on one source, rerun the case with that capability withheld or with its underlying fact changed, then observe whether the diagnosis changes appropriately.

## Compare policies on the same held-out cases

Four training cases supplied the traces for a short learned lesson. I then ran three model-driven conditions once each on the same four held-out cases. A fixed local policy provided a fourth baseline. The model conditions differed in the guidance supplied at the start. The table gives totals over the four cases.

| Guidance | Cases verified | Capability calls | Input tokens |
| --- | ---: | ---: | ---: |
| No prior guidance | 4 / 4 | 31 | 5,588 |
| Written runbook | 4 / 4 | 22 | 4,863 |
| Trace-derived lesson | 4 / 4 | 26 | 11,079 |
| Fixed local policy | 4 / 4 | 6 | 0 |

The learned instruction reduced top-level calls from 31 to 26 relative to starting fresh, yet input token use nearly doubled. A trace review showed that the lesson recommended consulting a summary that lagged behind the authoritative data. That step had appeared in every successful training run. The written runbook reached the same four verified outcomes with fewer calls and fewer input tokens. This experiment did not identify an accuracy winner.

The fixed policy exploits the narrow set of case types and has no model inference cost. One composite capability can also hide several lower-level operations. Comparing top-level calls across policies is informative about routing, but pricing a deployed system requires measuring the work beneath each call.

## What the next experiment needs to distinguish

A useful holdout would include different incident families and evidence availability. For example, two partitions could both be incomplete while only one has an authoritative status observation. A single global diagnosis would overstate what the agent knows. A stronger verifier would score supported and unresolved subsets separately and penalize an invented explanation for the second partition.

I would randomize run order, repeat each condition, and compare paired changes in verification rate alongside total model and downstream cost per verified resolution. Charge failed attempts, lesson generation, and any human review to the policy that incurred them. With four held-out cases drawn from the same templates as training, the observed counts expose a specific failure mode. They are too small to estimate transfer to new incident families.

The linked public experiment tracker demonstrates how prompt, model, retrieval, and dataset versions can be tied to a run. It is a separate reference implementation for experiment bookkeeping.
