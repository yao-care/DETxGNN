---
layout: default
title: Gesundheitsnachrichten
nav_order: 30
permalink: /news/
has_children: true
description: "Automatisch gesammelte Gesundheitsnachrichten zu den Arzneimitteln und vorhergesagten Indikationen von DETxGNN"
---

# Gesundheitsnachrichten

<div class="key-takeaway">
Automatisch gesammelte Gesundheitsnachrichten zu den Arzneimitteln und vorhergesagten Indikationen von DETxGNN. Jede Seite verlinkt auf den Arzneimittelbericht und zeigt, warum eine Meldung zugeordnet wurde.
</div>

---

## Alle Nachrichten

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Noch keine passenden Nachrichten.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Haftungsausschluss</strong><br>
Die Nachrichten auf dieser Seite werden automatisch gesammelt und dienen ausschließlich als Forschungsreferenz; sie stellen keine medizinische Beratung dar.
</div>
