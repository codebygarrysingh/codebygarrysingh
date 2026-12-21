---
layout: "post"
series: "case"
permalink: "/writing/versioned-rules/"
date: "2026-12-21"
order: 2
topic: "Document intelligence"
title: "Bitemporal queries for backdated regulatory amendments"
home_excerpt: "One amendment has an effective date and a recording date. Four boundary tests check which source passage a historical decision should cite."
description: "A three-row bitemporal history and four boundary assertions for retrieving the passage that was knowable at a decision cutoff."
---

In my document intelligence work, a citation had to survive changes to its source. An apparently simple request exposes the data-model problem. A reviewer asks which threshold applied on April 7. The source published a correction on April 10 and made it effective on April 5. Reconstructing the original decision and restating it with later knowledge should select different text. Sorting the search index by its newest revision answers only one of those questions.

## Construct the smallest history that distinguishes the queries

The following is a worked, synthetic rule history. All dates share one clock. Each bracketed interval includes its start and excludes its end. An unbounded end means no closing boundary has been recorded for that version.

| Source passage | Effective interval | Recorded interval | Threshold |
| --- | --- | --- | ---: |
| A | [Apr 1, ∞) | [Apr 1, Apr 10) | 100 |
| A | [Apr 1, Apr 5) | [Apr 10, ∞) | 100 |
| B | [Apr 5, ∞) | [Apr 10, ∞) | 125 |

The second row matters. On April 10 the system learns that A still describes the period before April 5. Closing the original row without retaining this shorter effective interval would erase part of the answer to a later historical query. Updating A’s effective end *in place* would also change what an April 8 observer could have known about April 7.

## Select before ranking

I would store a stable rule and scope key, two ranges, and an immutable passage reference including source revision and span. At daily granularity, both date inputs must fall within their respective ranges.

```sql
SELECT passage_id, source_revision, threshold
FROM rule_history
WHERE rule_id = :rule AND scope_id = :scope
  AND effective_during @> CAST(:decision_date AS date)
  AND recorded_during  @> CAST(:knowledge_date AS date)
```

The range containment operator implements the two interval tests. For intraday release or observation times, use timestamp ranges and a documented time zone. Lexical and vector retrieval can rank the qualified passages after the effective-date and recorded-date constraints are applied. A semantic similarity score cannot resolve two revisions that look almost identical. [Range bounds and containment operators](https://www.postgresql.org/docs/current/rangetypes.html)

## Four assertions for one amendment

| Decision date | Knowledge date | Expected passage | What this catches |
| --- | --- | --- | --- |
| Apr 7 | Apr 8 | A | Later knowledge leaking into an original decision |
| Apr 7 | Apr 10 | B | Both recorded intervals matching at the correction boundary |
| Apr 5 | Apr 11 | B | An off-by-one at the effective boundary |
| Apr 3 | Apr 11 | A | Loss of the still-valid historical slice |

For each assertion, check cardinality and passage identity as well as the numerical threshold. Returning two rows and taking the first makes a conflicting history look deterministic. Zero rows may be a valid answer for a scope that the rule never covered. In that case the answer should preserve the absence of applicable evidence.

I would publish the closing and replacement rows in one transaction and keep each source span anchored to an immutable revision. The test fixture demonstrates those requirements. It does not depend on a particular language model or scoring heuristic, so it can run before a new document reaches a search index.
