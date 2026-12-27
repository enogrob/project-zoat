---
layout: post
title: "Rich Visual Standard — Demonstration"
date: 2026-10-08
---

This is an **illustrative demo**, not evidence of implementation status.

{% assign concepts = "Intent|What the system seeks to explore;Meaning|How context and relations are expressed;Understanding|What can be provisionally concluded" | split: ";" %}
{% comment %} For reliable escaping and localization, prefer Front Matter arrays as below. {% endcomment %}

{% include visual-grid.html title="Semantic building blocks" items=page.concepts %}

{% include visual-perspectives.html id="holoflux-views" title="Three perspectives" items=page.perspectives %}

{% include visual-timeline.html title="Inquiry as a sequence (illustrative)" items=page.timeline %}

{% comment %} Only use progress bars when the underlying measurement is real and cited.
{% include visual-progress.html label="Verified completion" value=65 note="Source: ..." %}
{% endcomment %}
