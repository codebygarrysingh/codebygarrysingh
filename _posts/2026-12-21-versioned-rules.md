---
layout: "post"
series: "case"
permalink: "/writing/versioned-rules/"
date: "2026-12-21"
order: 2
featured: true
topic: "Document intelligence"
title: "Keeping a rule citable after it changes"
description: "Model amendments, exceptions, and effective dates so a reader can reconstruct the rule behind an earlier decision."
---

A search index can return the newest paragraph and still give the wrong answer. A decision made in April may depend on a rule later amended in June. Research on changing regulatory text led me to separate two questions. Which rule applied at the time, and which evidence was available when the decision was made?

## Two clocks and a passage

Imagine an instruction that takes effect on April 1, but its published correction first reaches the ingestion pipeline on April 5. Reconstructing the April 3 decision and recalculating it with later knowledge are different queries. A useful representation gives a rule a stable identity and gives each revision its own source span, effective interval, and recorded interval.

With half-open intervals, both predicates must hold for a revision to qualify.

```text
effective_from <= decision_time < effective_until
recorded_from  <= knowledge_as_of < recorded_until
```

An open end can represent a currently valid revision. Publishing a correction must also close or supersede the appropriate recorded interval. Otherwise two revisions can look current at the same instant.

## Preserve the scope of an exception

Consider the synthetic instruction “Review each transfer above 100 units unless it reverses an already reviewed transfer.” The threshold is a condition. The reversal clause is an exception scoped to that condition. Extracting the exception as a second independent instruction changes the outcome. Keep both spans, their relationship, and the revision they came from. An ambiguous attachment is a concrete reason to route a passage for review.

## Test historical answers directly

Build a tiny amendment sequence and ask the same question before and after each boundary. Check a decision exactly at the effective time, a late correction, and a repeal with no successor. Assert the selected revision, the exception that fired, and the quoted span. A system that returns the right wording with a citation to the wrong revision has failed the test.

Keeping old revisions increases retrieval work. Apply time and scope constraints before ranking feasible passages, then carry the chosen revision through to the final citation.
