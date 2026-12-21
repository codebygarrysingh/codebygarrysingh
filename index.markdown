---
layout: default
title: Garry Singh
description: Personal site of Garry Singh, a software engineer. Essays about work, questions from the notebook, and selected projects.
---
<div class="journal wrap">
  <header class="author-intro">
    <img class="author-portrait" src="{{ '/assets/images/garry.webp' | relative_url }}" width="839" height="1120" alt="Garry Singh" fetchpriority="high">
    <div class="author-copy">
      <h1>Hi, I’m Garry.</h1>
      <p>I’m a software engineer. I spent years tracing the numbers in financial reports back to the trades behind them. These days I follow the decisions an AI assistant makes to understand how it arrived at an answer.</p>
      <a class="journal-link" href="{{ '/about/' | relative_url }}">More about me <span aria-hidden="true">→</span></a>
    </div>
  </header>
  <div class="journal-columns">
    <section class="journal-writing" aria-labelledby="writing-heading">
      <h2 id="writing-heading">Selected writing</h2>
      <ul class="essay-list">{% assign selections = '/writing/agent-memory/,/writing/risk-snapshots/,/writing/dataset-copies/' | split: ',' %}{% for path in selections %}{% assign essay = site.posts | where: 'url', path | first %}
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
      <ul class="project-notes">
        <li><a href="{{ '/projects/market-risk-reporting/' | relative_url }}">Market risk reporting</a><p>A reporting platform I helped build so a change in a portfolio could be traced all the way back to one position.</p></li>
        <li><a href="{{ '/projects/document-intelligence/' | relative_url }}">Reading a rule in context</a><p>I worked on a way to follow a rule through revisions and find the exact passage that applied at the time.</p></li>
      </ul>
      <a class="journal-link" href="{{ '/projects/' | relative_url }}">All projects <span aria-hidden="true">→</span></a>
    </section>
  </div>
</div>
