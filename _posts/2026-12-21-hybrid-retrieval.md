---
layout: "post"
series: "case"
permalink: "/writing/hybrid-retrieval/"
date: "2026-12-21"
order: 5
topic: "Information retrieval"
title: "Diagnosing a hybrid retrieval miss"
description: "Follow a query through lexical search, vector search, and rank fusion to locate where the supporting passage disappeared."
source_key: "retrieval"
---

An error code is easy to match exactly. A paraphrased description of the same failure may share none of its words. Hybrid retrieval gives both queries a chance by combining lexical and semantic candidate lists. When an answer lacks support, inspect those lists before changing the generation prompt.

## Work through the fusion

One way to combine the lists is weighted reciprocal rank. Each passage earns a contribution from every list in which it appears. The underlying engines can produce scores in different units. Their ranks give the fusion step a common input.

For a small worked example, number ranks from one, set the smoothing constant to 10, and give each list equal weight. A passage ranked second by both receives `1/12 + 1/12 ≈ 0.167`. A passage ranked first by one list and absent from the other receives `1/11 ≈ 0.091`. Agreement can promote a passage even when neither retriever puts it first. The choice of rank origin, weights, and smoothing constant belongs in the experiment configuration.

## Watch the identity used to combine hits

Fusion needs a stable passage identifier. Two revisions can share an opening sentence. Two chunks of one document can support different claims. A shared document ID or a content-prefix fallback may collapse them prematurely. Inspect the public implementation’s identity fallback when adapting it to a versioned corpus. A revision ID plus a stable chunk locator is a better fit for a citation pipeline.

## Separate three measurements

For each frozen question, label the passage that supports the answer. Measure whether it entered either candidate pool, whether it survived the final context cutoff, and whether the answer cited it correctly. If the passage never entered the pool, a reranker cannot recover it. If it survived selection but the answer cites a neighboring passage, the candidate generator is the wrong place to fix the failure. Report results separately for identifier lookups and paraphrases because they stress different parts of the system.
