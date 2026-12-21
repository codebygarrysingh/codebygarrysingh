---
layout: "post"
series: "archive"
permalink: "/writing/dataset-copies/"
date: "2023-10-26"
revised: "2026-12-21"
topic: "Data architecture"
title: "Deletion propagation across dataset replicas"
home_excerpt: "A source record is removed while a derived index is offline. Version tracking and reconciliation determine whether it reappears after recovery."
description: "Trace what happens to access, consent, and deletion once a dataset has been copied or transformed."
---

A system can record that a person withdrew permission to use a dataset. Enforcing that decision requires knowing which copies, indexes, and derived tables exist. A durable log helps answer who requested a change. It cannot recall bytes already exported to an independent system.

## Follow one record

Imagine an original row, a cleaned table, and a search index built from the cleaned table. A deletion completes in the source while the index is offline. If the index resumes from an earlier snapshot without consuming the deletion, the record returns. A reliable design records a deletion event, versions each derivative, and reconciles the resulting index against the allowed source keys.

## Make the guarantee observable

Track the request, the affected derivative, the latest applied source version, and any exception that still needs action. Test the offline-index scenario and a restore from backup. Keeping identifying payloads outside an append-only audit log also reduces the number of places where deletion must be enforced.

The architecture question is concrete. Which copies can this system control, and what evidence shows that each of them applied the decision?
