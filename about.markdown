---
layout: default
title: Professional profile
permalink: /about/
description: Principal software engineer with experience in Spark and Kafka platforms, capital markets risk, document retrieval, and applied AI evaluation.
---
<header class="page-head"><p class="eyebrow">Professional profile</p><h1>Garry Singh</h1><p class="intro">I’m a principal software engineer with more than a decade of experience designing and operating distributed data platforms. My work runs from electronic order handling and portfolio risk calculations to document intelligence and agent evaluation.</p></header>
<div class="profile-grid"><div class="prose">
<h2>Capital markets and distributed computation</h2>
<p>I worked on trading systems that handled orders, hedges, and market data. On the reporting side, I designed Scala and Spark pipelines, Python and Java risk jobs, and warehouse models for positions, valuations, exposures, and P&amp;L. When a daily risk number moved overnight, we used lineage to identify the input or calculation that changed.</p>
<p><a href="{{ '/projects/market-risk-reporting/' | relative_url }}">Read the market risk architecture study →</a></p>
<h2>Streaming infrastructure and operations</h2>
<p>I led a messaging migration for electronic trading and built stream processing services for retail data. That work involved partitioning by business key, choosing schema and delivery guarantees, joining events to reference data, and handling retries. Through architecture reviews, release management, and production support, I’ve had to account for what happens when work stops between two commits.</p>
<p><a href="{{ '/projects/event-streaming/' | relative_url }}">Read the event-streaming project →</a></p>
<h2>Retrieval and evaluation</h2>
<p>I build ingestion, extraction, and retrieval workflows for documents that change over time. I use versioned evaluation sets and regression checks to isolate errors in candidate selection, answer generation, and citations. In a separate synthetic pilot, I compared an agent’s learned instructions with a written runbook and a fixed decision rule.</p>
<p><a href="{{ '/projects/document-intelligence/' | relative_url }}">Read the document retrieval project →</a></p>
</div><aside class="profile-scope"><h2>Technical practice</h2>
<dl><dt>Languages</dt><dd>Java, Python, Scala, SQL</dd>
<dt>Distributed data</dt><dd>Kafka, Spark Structured Streaming, Delta Lake, columnar storage, dimensional modeling</dd>
<dt>Applied AI</dt><dd>Hybrid retrieval, vector search, knowledge graphs, citation evaluation, LLMOps</dd>
<dt>Risk analytics</dt><dd>Value at risk, stress testing, liquidity risk, P&amp;L attribution, counterparty exposure</dd></dl></aside></div>
