---
layout: "post"
series: "archive"
permalink: "/writing/custom-assistants/"
date: "2023-11-11"
revised: "2026-12-21"
topic: "Assistant design"
title: "Task design and evidence retrieval for custom assistants"
description: "Decide whether a task needs instructions, retrieved evidence, or a change to the model itself."
---

A useful assistant starts with a task whose output can be checked. “Summarize the policy” is hard to score consistently. “Find the applicable limit on the requested date and quote the passage that establishes it” has an observable success condition.

## Match the mechanism to the task

Instructions can specify the response format and the conditions for abstaining. Retrieval supplies current passages at request time. Training changes model parameters and requires its own evaluation and release cycle. Frequently revised material is easier to maintain when its source, revision, and effective date can be updated independently of the model.

## Evaluate the failure you care about

Use a small corpus with two similar passages, including an obsolete one. Ask questions that differ only by date. Check which passage was retrieved, whether the answer used it, and whether the citation resolves to the correct revision. Include a question that the corpus cannot answer and score a supported abstention as a valid outcome.

A customized interface can make a task easier to reach. Its engineering value comes from the evidence it can retrieve, the decisions it can justify, and the failures its operator can detect.
