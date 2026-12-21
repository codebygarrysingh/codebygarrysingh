---
layout: project
order: 2
selected: true
area: Applied AI
title: Document intelligence and retrieval
summary: I developed retrieval workflows that connect extracted obligations to their source passages and track what changes between document revisions.
description: Engineering document ingestion, evidence-backed retrieval, and revision-aware obligation extraction.
source_key: retrieval
notes:
  - label: Keeping a rule citable after it changes
    path: /writing/versioned-rules/
  - label: Diagnosing a hybrid retrieval miss
    path: /writing/hybrid-retrieval/
---

## The problem

A document may contain a general rule in one paragraph and a qualifying exception in another. Later amendments add a second difficulty. A passage can match the question closely while belonging to a revision that was no longer applicable on the requested date.

## My contribution

I built ingestion and retrieval workflows that carry source references through to the answer. My work included extracting obligations, tracking changes, and combining lexical and vector search. I used evaluation datasets and versioned configurations to investigate changes in quality after updates to prompts, models, or retrieval logic.

## What to verify

A useful review follows a claim back to the exact revision and passage. I check whether the supporting passage entered the candidate list, whether it survived context selection, and whether the answer cited it correctly. That distinction tells the engineer where to investigate.

The public retrieval implementation shows how two ranked lists are combined. The related notes cover passage identity and the treatment of amendments.
