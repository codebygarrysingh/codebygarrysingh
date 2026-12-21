---
layout: "post"
series: "archive"
permalink: "/writing/capability-evaluation/"
date: "2023-11-04"
revised: "2026-12-21"
topic: "Evaluation design"
title: "Controlled evaluation of AI capability gains"
description: "Define what improved, freeze the comparison, and inspect whether the gain survives a change in the task."
---

Predicting accelerating machine capability is easier than measuring it. A system that completes more tasks after an update might have a better model, more time per task, a larger tool budget, or access to examples similar to the test.

## Define the unit of improvement

For a document question, success might require a correct answer and the passage that supports it. For a planning task, use a verifiable final state and bound the number of interactions. Freeze these definitions before running a comparison. Save unsuccessful attempts as well as successes so that retries remain visible in the cost.

## Test transfer

Evaluate a fixed set for regression, then introduce unseen cases with different wording, unfamiliar layouts, or missing evidence. Count cases that newly pass and cases that newly fail. Identical aggregate success rates can hide a complete exchange between those groups.

A repeatable improvement on one task is worth reporting on its own terms. Evidence for acceleration requires a series of comparable measurements over time, with the resource budget and evaluation difficulty accounted for at each step.
