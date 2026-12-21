---
layout: default
---

<head>
  <!-- Other head elements -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css">
    <link rel="stylesheet" type="text/css" href="{{ '/assets/style/main.css' | relative_url }}">
</head>

<body>
<div class="intro">
  <div class="text">
<p>I design distributed data systems, machine learning pipelines, and software for financial markets.</p>


    <p>I study software engineering at the University of Oxford.</p>
  </div>
	  <img class="profile-image" src="{{ '/assets/images/logo.jpg' | relative_url }}" alt="Your Picture">
	  
</div>
<br>

<div class="blog-posts">
  <!-- Latest Publications -->
  <h1 class="publications-title">Latest Publications</h1>

  <br>
  <ul> <!-- Remove list-style bullets -->
    {% for post in site.posts %}
      <li>
	  	<hr>
        <!--<img class="img-responsive" src="/assets/images/{{ post.name | remove: '.markdown' }}.jpg" alt="Image Description">-->
        <h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a> <span class="post-date">{{ post.date | date: "%b %d, 2023" }}</span></h2> <!-- Add post date -->
		<h2><span class="post-date-mob">{{ post.date | date: "%b %d, 2023" }}</span></h2>
        {{ post.excerpt | strip_html | replace: "In the Brief", "" | truncatewords: 50 }}
      </li>
    {% endfor %}
  </ul>
  
  <!-- Upcoming Publications -->
  <h1 class="publications-title">Upcoming Publications</h1>
  <br>
  <ul class="upcoming-publications-list">
    <li>	<hr>Supervised Learning: All you need to know to get started<span class="coming-soon-tag">Coming Soon</span></li>
  </ul>
</div>
</body>
