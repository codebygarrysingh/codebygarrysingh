---
layout: default
---
<section class="hero">
  <div class="hero-copy">
    <p class="kicker"><span class="line"></span>Principal software engineer</p>
    <h1>Building with<br><em>AI &amp; data.</em></h1>
    <p class="lead">I’m Garry Singh. I design systems that turn documents, market data, and streams of events into answers people can trace.</p>
    <a class="button" href="{{ '/blog/' | relative_url }}">Explore my writing <span aria-hidden="true">↗</span></a>
  </div>
  <figure class="portrait"><img src="{{ '/assets/images/garry.webp' | relative_url }}" alt="Garry Singh" width="840" height="1120" fetchpriority="high"><figcaption>Garry Singh <span>Toronto, Canada</span></figcaption></figure>
</section>
<section class="section"><div class="section-head"><h2>Engineering practice</h2><a href="{{ '/about/' | relative_url }}">About me <span aria-hidden="true">↗</span></a></div>
  <div class="practice"><div><h3>AI systems</h3><p>Hybrid retrieval, source citations, and evaluations that catch regressions before a release.</p></div><div><h3>Streaming data</h3><p>Event-driven pipelines with replay, reconciliation, and a clear account of where each record went.</p></div><div><h3>Market risk</h3><p>Position and valuation data for stress testing, exposure monitoring, and explaining changes in P&amp;L.</p></div></div>
</section>
<section class="section writing"><div class="section-head"><h2>Recent writing</h2><a href="{{ '/blog/' | relative_url }}">All articles <span aria-hidden="true">↗</span></a></div>
{% include post-list.html limit=3 %}
</section>
