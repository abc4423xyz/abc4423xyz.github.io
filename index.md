---
title: Home
layout: default
nav_order: 1
---

# Literature Review

Research notes on river engineering and ecology

---

## Recent Reviews

{% assign reviews = site.pages | where: "review", true | sort: "review_date" | reverse %}

<div class="review-history" markdown="0">
{% for paper in reviews %}
{% assign ref = site.data.references[paper.bibkey] %}
<div class="review-row">
  <span class="review-date">{{ paper.review_date | date: "%Y.%m.%d" }}</span>
  <span class="review-topic" data-topic="{{ paper.topic | escape }}">{{ paper.topic | escape }}</span>
  <a href="{{ paper.url | relative_url }}">{{ ref.citation | default: paper.title | escape }}</a>
  {% if paper.pdf %}
  <a class="pdf-link" href="{{ paper.pdf | escape }}" target="_blank" rel="noopener noreferrer">PDF 🔒</a>
  {% endif %}
</div>
{% endfor %}
</div>

---

## About this site

本サイトでは、既往研究の主要な知見、研究方法、
研究上の課題、および自身の研究への応用について整理する。
