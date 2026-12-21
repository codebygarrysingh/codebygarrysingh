---
layout: project
order: 3
area: Applied AI
title: Regulatory knowledge graphs
feature_order: 1
home_excerpt: Mapping obligations, exceptions, and amendments to the source passages that determine where a rule applies.
summary: I built document ingestion, obligation mapping, and retrieval workflows that trace an answer to the source revision and the exception that governs it.
description: Evidence-backed retrieval, scoped exceptions, versioned knowledge graphs, hybrid ranking, and evaluation of document changes.
stack: [Python, SQL, RAG, BM25, vector search, knowledge graphs, citation evaluation]
source_key: retrieval
notes:
  - /writing/versioned-rules/
  - /writing/hybrid-retrieval/
references:
  - label: Reciprocal rank fusion research paper
    url: https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf
  - label: Provenance model for revisions
    url: https://www.w3.org/TR/prov-dm/#term-revision
---

## Obligation scope and applicability

I built ingestion and retrieval workflows for changing regulatory documents and worked on extracting obligations into a knowledge graph. My work included semantic search, change detection, source traceability, and regression evaluation across prompt and model revisions. One difficult case occurs when a retrieved passage contains the exact terms from the question and its exception applies to a different condition. A citation could look impeccable while the conclusion was wrong.

## Preserve the structure that determines the answer

The research investigated extracting nested conditions, linking obligations to their source passages, and retaining superseded information for historical queries. A practical representation gives a clause a stable identity, each published revision a distinct identity, and each extracted condition or exception a source span inside that revision. An exception also needs an explicit relationship to the condition it qualifies. A document-level tag cannot express that scope.

This **synthetic policy** illustrates the distinction.

> A transfer above 250 units needs a second review. A reversal is exempt from that review. A transfer to an unverified destination always needs a second review.

For this wording, the review decision is `(above_limit AND NOT reversal) OR unverified_destination`. Attaching the exemption to the entire paragraph would produce `(above_limit OR unverified_destination) AND NOT reversal`. Both expressions use all the right concepts. A reversal to an unverified destination distinguishes them.

| Test case | Correctly scoped rule | Exception attached to whole paragraph |
| --- | --- | --- |
| Above limit, ordinary transfer, verified destination | Review | Review |
| Above limit, reversal, verified destination | Exempt | Exempt |
| Above limit, reversal, unverified destination | **Review** | **Exempt** |

A test corpus containing only the first two cases would accept both extractions. The third case belongs in the regression set. If the text leaves precedence genuinely ambiguous, the system should retain both candidate interpretations and send the cited spans for human review.

## Connect revisions, retrieval, and generation

When an amendment replaces a threshold, the new interpretation needs a new revision. The original revision must still explain decisions that relied on it. The retrieval request therefore carries document scope and the relevant time horizon. Historical reconstruction may also require when a revision became known to the system. Closing an active revision and retaining its provenance allows an earlier decision to point back to the evidence available then.

For passage selection, the public Python implementation combines lexical and dense rankings. It takes candidates from each retriever, adds weighted reciprocal-rank contributions, sorts the merged candidates, and truncates the result to the context budget. Rank fusion can recover a semantically similar passage that lacks an exact phrase. It cannot decide whether a newer wording superseded an older one. A production corpus needs revision-aware passage identity and scope checks alongside scoring.

## Localize failures before tuning the model

I use separate evaluation questions for successive stages. Did ingestion preserve the exception span? Did extraction attach it to the intended clause? Was the correct revision eligible and present in the candidate pool? Did it survive context selection? Finally, do the quoted words support the answer for the supplied facts? Versioned prompts, retrieval settings, and evaluation datasets make changes between runs attributable.

One useful amendment test changes only the numerical threshold. Queries on either side of the effective date should select different revisions. A question about an unchanged exception should retain its interpretation and point to a valid span in each revision. This checks both sensitivity to real changes and stability where the meaning stayed the same. Aggregate answer accuracy alone cannot expose which of those properties regressed.
