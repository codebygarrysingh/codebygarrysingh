---
layout: project
order: 4
feature_order: 2
area: Regulatory research
title: Process knowledge learning and forgetting models
summary: I worked on a regulatory graph prototype that retired superseded obligations from current queries while preserving the evidence needed to reconstruct earlier compliance decisions.
home_excerpt: Retiring superseded obligations from current decisions while retaining the rule history needed for audit.
description: Amendment detection, versioned obligation state, and historical replay in a regulatory knowledge graph prototype.
notes:
  - /writing/versioned-rules/
---
## Updating the active obligation graph

A compliance analyst who opens a rule today and a reviewer investigating a decision made last quarter may need different answers from the same graph. An amendment can change a threshold while leaving the affected products and exceptions intact. Simply adding the new threshold leaves two apparently applicable values. Overwriting the old value destroys part of the evidence behind the earlier decision.

My research adapted the process knowledge learning and forgetting model (PKLFM) to regulatory obligations. The prototype used amendment and repeal signals to identify potentially obsolete obligations. Learning recorded a new interpretation and its source. Forgetting retired the superseded interpretation from active use while keeping the earlier version available for historical queries. The unit of change matters. A single revised clause can affect one obligation inside a document that otherwise remains in force.

## A partial supersession

Consider an illustrative policy covering two classes of securities. An amendment changes the review threshold for one class. The other class still uses the original threshold. Retiring the entire original rule on the amendment date would silently remove a valid obligation.

I would represent the replacement with its affected scope, effective date, and source reference. If the initial extraction treated both classes as a single obligation, the update needs to split their applicability. The earlier source remains citable for both historical decisions about the amended class and current decisions about the unaffected class. A low extraction confidence is a reason to send the proposed change for review. It is insufficient evidence that an obligation has ceased to apply.

## Testing learning and forgetting independently

The prototype was exercised with simulated amendments and repeals. For a reproducible test, I would give each update a fixed publication order and query the graph after every event.

| Query | Expected result in the illustrative case |
| --- | --- |
| Amended class after the effective date, with the amendment known | The new threshold and the amending passage |
| Unaffected class on the same date | The original threshold and its still-applicable passage |
| Decision made before the amendment was known | The interpretation available at the original decision cutoff |
| Same amendment delivered twice | One effective transition and a stable revision history |

These checks measure different failures. Returning the old rule in a current query exposes incomplete retirement. Losing it from historical replay exposes excessive retirement. An aggregate extraction score can hide either error. The research prototype established a method for testing these transitions on controlled updates. Performance across a broader regulatory corpus remains an evaluation question.
