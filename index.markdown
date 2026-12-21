---
layout: default
title: Garry Singh
description: Garry Singh’s personal portfolio and technical writing on middle-office risk, regulatory compliance, securities, and corporate treasury.
---
<div class="journal wrap">
  <header class="author-intro">
    <img class="author-portrait" src="{{ '/assets/images/garry.webp' | relative_url }}" width="839" height="1120" alt="Garry Singh" fetchpriority="high">
    <div class="author-copy">
      <h1>I’m Garry Singh.</h1>
      <p>I’m a principal software engineer in financial services. I specialize in middle-office risk and compliance, from securities valuation and P&amp;L attribution in capital markets to liquidity reporting in corporate treasury. My experience also spans investment banking and retail banking. My current research follows regulatory obligations through amendments so a reviewer can reconstruct the rule behind a decision.</p>
      <a class="journal-link" href="{{ '/about/' | relative_url }}">More about me <span aria-hidden="true">→</span></a>
    </div>
  </header>
  <div class="journal-columns">
    <section class="journal-writing" aria-labelledby="writing-heading">
      <h2 id="writing-heading">Selected writing</h2>
      <ul class="essay-list">{% assign selections = '/writing/risk-snapshots/,/writing/versioned-rules/,/writing/agent-memory/' | split: ',' %}{% for path in selections %}{% assign essay = site.posts | where: 'url', path | first %}
        <li><article>
          <h3><a href="{{ essay.url | relative_url }}">{{ essay.title | escape }}</a></h3>
          <p>{{ essay.home_excerpt | escape }}</p>
          <time datetime="{{ essay.date | date: '%Y-%m-%d' }}">{{ essay.date | date: '%B %-d, %Y' }}</time>
        </article></li>{% endfor %}
      </ul>
      <a class="journal-link" href="{{ '/blog/' | relative_url }}">All writing <span aria-hidden="true">→</span></a>
    </section>
    <section class="journal-projects" aria-labelledby="projects-heading">
      <h2 id="projects-heading">Selected projects</h2>
      <ul class="project-notes">{% assign featured = site.projects | where_exp: 'project', 'project.feature_order' | sort: 'feature_order' %}{% for project in featured %}
        <li><a href="{{ project.url | relative_url }}">{{ project.title | escape }}</a><p>{{ project.home_excerpt | escape }}</p></li>{% endfor %}
      </ul>
      <a class="journal-link" href="{{ '/projects/' | relative_url }}">All projects <span aria-hidden="true">→</span></a>
    </section>
  </div>
</div>
