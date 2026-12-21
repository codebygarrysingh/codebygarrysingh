---
layout: "post"
series: "case"
permalink: "/writing/hybrid-retrieval/"
date: "2026-12-21"
order: 5
topic: "Information retrieval"
title: "Passage identity collisions in reciprocal rank fusion"
description: "In a fixed-input replay, two passages sharing an identifier collapsed into a single high-scoring result containing the wrong text."
source_key: "retrieval"
---

My public hybrid retriever requests up to 20 candidates from a vector index and 20 from a BM25 index. Both lists can contain the required evidence and the final five passages can still omit it. The interesting failure happens between retrieval and generation, while the code decides which results represent the same passage.

## Trace one query through the implementation

In the pinned implementation, dense search runs first. Lexical search runs second. The fusion loop ignores the engines’ raw similarity scores and enumerates each list starting at zero. With the defaults, each appearance contributes `weight / (60 + rank)`. The weights are 0.7 for dense and 0.3 for lexical. The function sorts the accumulated scores and takes the first five documents. Despite the parameter name `rerank_top_k`, this path contains no separate learned reranker.

Suppose the dense list puts passage A first and B second, while the lexical list puts B first. With distinct passage identifiers, B finishes first.

| Passage | Dense contribution | Lexical contribution | Total |
| --- | ---: | ---: | ---: |
| A | 0.7 / 60 | 0 | 0.011667 |
| B | 0.7 / 61 | 0.3 / 60 | 0.016475 |

The benefit of agreement depends on recognizing B on both passes. The published RRF paper describes the underlying rank aggregation method. The weights, zero-based rank and output cutoff here are choices made by this implementation. [Original reciprocal rank fusion paper](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)

## Change the identity and the returned text changes

The code uses `metadata["doc_id"]` when available, otherwise the first 64 characters of the passage. The first sighting creates a result object containing the original text. Later sightings add score to that object.

Now give A and B the same document ID. They might be an original paragraph and its amendment, or neighboring chunks from one source. The loop creates a single result containing A, adds both dense contributions and B’s lexical contribution, and returns **A with a score of 0.028142**. B supplied the exact lexical match, yet its text has disappeared. Raising the final context limit would still return a single result for this key.

I reproduced both results by running the pinned fusion method in isolation against two in-memory passage records. Neither search backend nor a language model was involved. This isolates the score and document-selection behavior from variability in candidate retrieval.

## A regression check with no model calls

1. Supply those two fixed ranked lists directly to the fusion stage. With distinct keys, assert that B is first and its text and revision are preserved.
2. Give the passages a shared document-level ID. Check the returned text as well as the number of results. A score-only assertion would miss the loss of B.
3. Remove the IDs and supply two different passages with identical 64-character openings. This exercises the fallback independently.
4. For a revised implementation, use an identity scoped to source, revision and chunk. Repeated sightings of that same passage should contribute at most once per ranked list, using its best rank. Two historical revisions should remain independently inspectable.

In corpus evaluation I would record support-passage recall in the candidate union, after fusion, and inside the final context budget. A drop specifically between the first two measurements points to identity or aggregation. Those measurements also make it possible to change the chunk key without quietly inflating recall through duplicates.
