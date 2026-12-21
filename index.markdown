---
layout: default
title: Garry Singh
description: Engineering portfolio of Garry Singh. Distributed market risk, event streaming, hybrid retrieval, and agent evaluation, with architecture studies and code investigations.
---
<section class="hero-shell" aria-labelledby="specialty">
  <div class="hero wrap">
    <div class="hero-copy">
      <p class="eyebrow">Principal software engineer</p>
      <h1 id="specialty">Market risk, streaming data, <em>and applied AI.</em></h1>
      <p class="hero-detail">I’m Garry Singh. I build risk calculations in Java and Python, Kafka event pipelines, and retrieval systems that can trace an answer to its source.</p>
      <div class="hero-links"><a class="primary-link" href="{{ '/projects/market-risk-reporting/' | relative_url }}">Read the risk study <span aria-hidden="true">→</span></a><a class="quiet-link" href="{{ '/about/' | relative_url }}">Professional profile</a></div>
    </div>
    <div class="portrait-frame"><img class="portrait" src="{{ '/assets/images/garry.webp' | relative_url }}" alt="Garry Singh" width="839" height="1120" fetchpriority="high"></div>
  </div>
</section>
<div class="wrap home-content">
  <section class="flagship" aria-labelledby="flagship-title">
    <div class="flagship-copy">
      <p class="eyebrow">Capital markets infrastructure</p>
      <h2 id="flagship-title"><a href="{{ '/projects/market-risk-reporting/' | relative_url }}">Inside a distributed market risk platform</a></h2>
      <p>More than 10 million position metrics flowed through the platform each day. A portfolio stress result depended on applying the <strong>same scenario</strong> across instruments before aggregating their losses.</p>
      <p class="methods flagship-stack">Scala · Spark Structured Streaming · Delta Lake · SQL</p>
      <dl class="results"><div><dt>40%</dt><dd>shorter end-to-end batch time</dd></div><div><dt>50%</dt><dd>improvement in downstream reporting performance</dd></div></dl>
    </div>
    <figure class="lineage">
      <figcaption>How a portfolio stress result is assembled</figcaption>
      <ol>
        <li><strong>Pin the inputs</strong><span>Position snapshot · market data cutoff · scenario version</span></li>
        <li><strong>Revalue each position</strong><span>Apply a common scenario to each instrument in the portfolio.</span></li>
        <li><strong>Aggregate by scenario</strong><span>Sum the instrument changes within each scenario, then compare portfolio losses.</span></li>
      </ol>
      <a href="{{ '/writing/risk-snapshots/' | relative_url }}">Trace a restatement to one position <span aria-hidden="true">→</span></a>
    </figure>
  </section>
  <section class="home-section" aria-labelledby="more-projects">
    <div class="section-heading"><h2 id="more-projects">More engineering projects</h2><a class="text-link" href="{{ '/projects/' | relative_url }}">Project index <span aria-hidden="true">→</span></a></div>
    <div class="project-shelf">{% assign projects = site.projects | sort: 'order' %}{% for project in projects offset:1 %}
      <article><p class="eyebrow">{{ project.area | escape }}</p><h3><a href="{{ project.url | relative_url }}">{{ project.title | escape }}</a></h3><p>{{ project.summary | escape }}</p><p class="methods">{{ project.stack | slice: 0, 4 | join: ' · ' | escape }}</p><a class="read-link" href="{{ project.url | relative_url }}" aria-label="Read {{ project.title | escape }}">Read project <span aria-hidden="true">→</span></a></article>
    {% endfor %}</div>
  </section>
  <section class="home-section" aria-labelledby="investigations">
    <div class="section-heading"><h2 id="investigations">From the engineering notebook</h2><a class="text-link" href="{{ '/blog/' | relative_url }}">All notes <span aria-hidden="true">→</span></a></div>
    <ul class="notes-list">{% assign paths = '/writing/hybrid-retrieval/,/writing/stream-replay/,/writing/sensor-forecast-evaluation/' | split: ',' %}{% for path in paths %}{% assign note = site.posts | where: 'url', path | first %}{% include note-row.html post=note %}{% endfor %}</ul>
  </section>
</div>
