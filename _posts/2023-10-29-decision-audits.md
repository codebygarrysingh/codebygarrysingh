---
layout: "post"
series: "archive"
permalink: "/writing/decision-audits/"
date: "2023-10-29"
revised: "2026-12-21"
topic: "Model governance"
title: "Audit records for automated decisions"
description: "A replayable decision record separates the rule that applied, the model output, and the final disposition."
---

An automated decision can be hard to explain even when its model is deterministic. An upstream feature may have changed, an eligibility rule may have expired, or a reviewer may have overridden the output. Reconstructing the decision requires enough context to separate those causes.

## Define the decision record

Record the input snapshot reference, feature transformation version, applicable rule revision, model version, output, and final disposition. When a human reviews a case, record the reason and the evidence used. Keep access to sensitive payloads separate from the metadata needed to locate them.

## Test a boundary

Suppose a synthetic workflow routes scores of 0.80 and above for review. Exercise values just below, at, and just above the threshold. Then replay the same cases under a new threshold. A reviewer should be able to explain exactly which outcomes changed and point to the revision that caused the change.

Aggregate accuracy can hide a failure concentrated in a small set of cases. Inspect error rates by relevant operating conditions and show the sample size for each. A thinly populated group is evidence of uncertainty, even when its measured error happens to be zero.
