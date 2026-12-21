---
layout: default
title: Garry Singh
description: Garry Singh is a principal software engineer working on AI, data infrastructure, and capital markets systems.
---
<section class="hero" aria-labelledby="profile-name">
  <div class="hero-copy">
    <p class="eyebrow">Principal Software Engineer</p>
    <h1 id="profile-name">Garry Singh</h1>
    <p class="lead">I design AI and data platforms for work that needs a clear audit trail.</p>
    <p class="hero-detail">Over the past decade, I’ve built systems for market risk reporting, real-time event processing, and searching complex documents.</p>
    <div class="hero-links"><a class="primary-link" href="{{ '/projects/' | relative_url }}">View projects <span aria-hidden="true">→</span></a><a class="text-link" href="{{ '/about/' | relative_url }}">Read my profile</a></div>
  </div>
  <img class="portrait" src="{{ '/assets/images/garry.webp' | relative_url }}" alt="Portrait of Garry Singh" width="839" height="1120" fetchpriority="high">
</section>
<section class="work-section" aria-labelledby="selected">
  <div class="section-heading"><h2 id="selected">Selected work</h2><a class="text-link" href="{{ '/projects/' | relative_url }}">All projects <span aria-hidden="true">→</span></a></div>
  {% assign selected = site.projects | where: 'selected', true | sort: 'order' %}
  {% include project-list.html projects=selected %}
</section>
