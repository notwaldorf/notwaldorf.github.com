---
layout: layout
title: "Books"
splashtitle: "Book reviews"
---

Since 2019-ish I've been trying to write reviews for every book I read. 
You can follow these here, on [Goodreads](https://www.goodreads.com/user/show/27136484-monica), or as an
[RSS feed](/reads.xml). I used to try
to only read "good" literary fiction, but life is short, I am tired, and now that mix is eclectic. I try to be fair in reviews and not take away stars because a book is trash (in my universe, both Sally Rooney and Fourth Wing can get 5 stars). You'll notice I mostly read 3 stars and up: I've become very good at selecting what I read and it's rare I'll find complete misses.

<style>
.horizontal {
  display: flex;
  gap:10px;
}
table {
  display: grid;
  border-collapse: collapse;
  gap: 4px;
  max-width: 100%;
  overflow: scroll;
}
table.small {
  grid-template-columns: 1fr 8fr;
}
table.all {
  grid-template-columns: 2.5fr 1fr 0.7fr 0.7fr;
  font-size: var(--fs-meta);
}
table.stats {
  grid-template-columns: 80px 80px 100px 100px;
}
table.stats td { text-align: center; }

thead,
tbody,
tr {
  display: contents;
}

th,
td {
  font-size: inherit;
}
td.small {
  font-size: var(--fs-meta);
}
td.center {
  text-align: center;
}
th {
  border-bottom: 3px solid var(--ink);
  text-align: center;
  font-size: var(--fs-meta);
}
table.all td {
  padding-top: 10px;
  padding-bottom: 10px;
}
td a:link, td a:visited {
  color: var(--ink);
  text-decoration-color: var(--accent);
  text-decoration-thickness: .125em;
}
tr.full {
  display: none;
}
tr.full.show {
  display: contents;
}
tr.full td {
  grid-column: 1 / -1;
  padding: 20px 40px;
  border-left: 3px solid #ddd;
  font-size: inherit;
  line-height: 1.5;
}

td img {
  margin: 0 !important;
  padding: 0 !important;
  width: 54px;
  height: auto;
}
button {
  background: transparent;
  font-family: inherit;
  font-size: inherit;
  margin: 0;
  padding: 0;
  border: none;
  cursor: pointer;
  font-weight: bold;
  border-bottom: 2px solid var(--accent);
  color: var(--ink);
}
tr.full td button {
  margin-right: 24px;
}
@media screen and (max-width:600px) {
  table.stats {
    grid-template-columns: 60px 70px 80px 80px;
  }
  table.all {
    grid-template-columns: 2fr 0.5fr 0.7fr 0.7fr;
  }
  tr.full td {
    max-width: 100%;
    padding: 16px;
  }
}

</style>
<script>
  function toggleReview(el) {
    const tr = el.parentElement.parentElement;
    const nextTr = tr.nextElementSibling;
    nextTr.classList.toggle('show');
  }
  function hideReview(el) {
    const tr = el.parentElement.parentElement;
    tr.classList.remove('show');
  }
  function copyReview(el) {
    const tr = el.parentElement.parentElement;
    const copyText = tr.querySelector('div').textContent;
    navigator.clipboard.writeText(copyText);
  }
</script>

<h3>Some stats for the nerds (me)</h3>
<table class="stats">
  <thead>
    <tr>
      <th>Year</th>
      <th>Books read</th>
      <th>Average rating</th>
      <th>Standard deviation</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>2026</td><td>53</td><td>3.52</td><td>0.84</td></tr>
    <tr><td>2025</td><td>40</td><td>3.31</td><td>0.86</td></tr>
    <tr><td>2024</td><td>43</td><td>3.41</td><td>0.76</td></tr>
    <tr><td>2023</td><td>62</td><td>3.30</td><td>0.79</td></tr>
    <tr><td>2022</td><td>31</td><td>3.59</td><td>1.15</td></tr>
    <tr><td>2021</td><td>45</td><td>3.59</td><td>1.00</td></tr>
    <tr><td>2020</td><td>31</td><td>3.79</td><td>0.92</td></tr>
    <tr><td>2019</td><td>28</td><td>3.50</td><td>1.04</td></tr>
  </tbody>
</table>



<h3>Ratings explained</h3>
<table class="small">
<tbody>
<tr>
  <td><b>5/5</b></td>
  <td>Loved it a lot, would reread. I am not precious with 5 stars</td>
</tr>
<tr>
  <td><b>4/5</b></td>
  <td>I liked it, but I probably won't reread it again</td>
</tr>
<tr>
  <td><b>3/5</b></td>
  <td>It was fine. It wasn't amazing but it was a fun read and I don't regret reading it</td>
</tr>
<tr>
  <td><b>2/5</b></td>
  <td>I didn't like this *at all* and I'll probably say it was badly written</td>
</tr>
<tr>
  <td><b>1/5</b></td>
  <td>This book literally pissed me off</td>
</tr>
<tr>
  <td>n/a</td>
  <td>I didn't feel comfortable rating this book because it was either about facts, or I didn't finish it (which doesn't necessarily mean I didn't love it; I'm looking at you John Banville.)
  </td>
</tr>
</tbody>
</table>
<br>

<h3>The firehose</h3>
<table class="all">
  <thead>
    <tr>
      <th>Title</th>
      <th>Finished</th>
      <th>Rating</th>
      <th>Review</th>
    </tr>
  </thead>
  <tbody>
    {% for book in site.data.books %}
    <tr>
      <td class="horizontal">
      {% if book.image %}<img src="{{ book.image }}">{% endif %}
        <div>
          <a href="https://www.goodreads.com/book/show/{{ book.gr_id }}" target="_blank">
            {{ book.title }}
          </a>
          <div>{{ book.author }}</div>
        </div>
      </td>
      <td class="small">{{ book.read }}</td>
      <td class="center stars">
        {% if book.rating != 0 %}
          <b>{{ book.rating }}</b>/5
        {% else %}
          n/a
        {% endif %}
      </td>
      <td class="center read">
        {% if book.review and book.review != "" and book.review != "None"%}
          <button onclick="toggleReview(this)">read ▿</button>
        {% else %}
          n/a
        {% endif %}
      </td>
    </tr>
    {% if book.review != "" %}
      <tr class="full">
        <td><div>{{ book.review }}</div>
        <br>
        <button onclick="hideReview(this)">close ⌃</button>
        <button onclick="copyReview(this)">copy to clipboard</button>
        </td>
      </tr>
    {% endif %}
    {% endfor %}
  </tbody>
</table>
