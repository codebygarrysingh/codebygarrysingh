---
layout: default
title: Engineering portfolio
---
<section class="hero">
  <div>
    <p class="label">Principal software engineer</p>
    <h1>AI systems and<br>data infrastructure.</h1>
    <p class="intro">I’m Garry Singh. I build retrieval systems that cite their evidence, streaming pipelines that recover from retries, and market risk platforms that explain a change in a portfolio.</p>
    <div class="actions"><a class="button" href="{{ '/blog/' | relative_url }}">Read the case studies <span aria-hidden="true">→</span></a><a href="#repositories">Browse repositories</a></div>
  </div>
  <figure class="example">
    <figcaption><span class="example-bar" aria-hidden="true"></span>Reconciliation example</figcaption>
    <p class="example-title">What explains the extra receipt?</p>
    <fieldset class="cases">
      <legend class="visually-hidden">Choose a synthetic input at a common cutoff</legend>
      <input class="visually-hidden" type="radio" name="input-case" id="repeated" checked>
      <label for="repeated">Repeated key</label>
      <input class="visually-hidden" type="radio" name="input-case" id="missing">
      <label for="missing">Missing key</label>
      <div class="case repeated"><dl>
        <div><dt>Source receipts</dt><dd>p7 · p9 · p9</dd></div>
        <div><dt>Indexed keys</dt><dd>p7 · p9</dd></div>
        <div><dt>Missing keys</dt><dd>∅</dd></div>
      </dl><p>Both keys are indexed. A second receipt for p9 accounts for the +1 difference.</p></div>
      <div class="case missing"><dl>
        <div><dt>Source receipts</dt><dd>p7 · p8 · p9</dd></div>
        <div><dt>Indexed keys</dt><dd>p7 · p9</dd></div>
        <div><dt>Queue receipt</dt><dd>p8 pending</dd></div>
      </dl><p>The difference is still +1. A queue receipt at the same cutoff accounts for p8.</p></div>
    </fieldset>
    <a href="{{ '/writing/agent-memory/' | relative_url }}">See how the verifier decides <span aria-hidden="true">→</span></a>
  </figure>
</section>
<section id="projects" class="band">
  <div class="section-head"><h2>Selected projects</h2><a href="{{ '/blog/' | relative_url }}">All case studies <span aria-hidden="true">→</span></a></div>
  <div class="projects">
    {% assign featured = site.posts | where: 'featured', true | sort: 'order' %}{% for post in featured %}
    <article><p class="label">{{ post.topic | escape }}</p><h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3><p>{{ post.description | escape }}</p><a class="read" href="{{ post.url | relative_url }}" aria-label="Read {{ post.title | escape }}">Read case study <span aria-hidden="true">→</span></a></article>
    {% endfor %}
  </div>
</section>
<section id="repositories" class="band repos"><div class="section-head"><h2>Public repositories</h2></div>
  <ul>{% for repo in site.data.repositories %}<li><a href="{{ repo.url | escape }}"><span>{{ repo.title | escape }}</span><span aria-hidden="true">↗</span></a><p>{{ repo.description | escape }}</p></li>{% endfor %}</ul>
</section>
