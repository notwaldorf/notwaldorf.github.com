#!/usr/bin/env python3
"""
Add one book to the top of _data/books.yaml, from the "Add a book" workflow form.

Goodreads puts a bot check in front of the shelf, so the Actions runner can't read
it. The form values arrive as BOOK_* environment variables instead. If no cover
is given, this looks for one on Open Library.
"""

import importlib.util
import json
import os
import re
import urllib.parse
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

# parse-goodreads.py has a dash in its name, so a plain import doesn't work.
_spec = importlib.util.spec_from_file_location(
    'parse_goodreads', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parse-goodreads.py'))
gr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gr)


def field(name):
    return re.sub(r'\s+', ' ', os.environ.get(f'BOOK_{name}', '')).strip()


def parse_book_id(link):
    m = re.search(r'/book/show/(\d+)', link) or re.fullmatch(r'(\d+)', link)
    if not m:
        raise SystemExit("The Goodreads link should look like "
                         "https://www.goodreads.com/book/show/12345-some-title")
    return m.group(1)


def parse_read_date(text):
    if not text:
        return datetime.now(ZoneInfo('America/Los_Angeles')).strftime('%Y/%m/%d')
    try:
        return datetime.strptime(text.replace('/', '-'), '%Y-%m-%d').strftime('%Y/%m/%d')
    except ValueError:
        raise SystemExit("The date should look like 2026-12-28.")


def last_name_first(author):
    if ',' in author or ' ' not in author:
        return author
    first, last = author.rsplit(' ', 1)
    return f'{last}, {first}'


def find_cover(title, author):
    query = urllib.parse.urlencode(
        {'title': title, 'author': author, 'fields': 'cover_i', 'limit': 5})
    req = urllib.request.Request(f'https://openlibrary.org/search.json?{query}',
                                 headers={'User-Agent': 'notwaldorf.github.com book sync'})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            docs = json.load(response).get('docs', [])
    except (OSError, ValueError) as e:
        print(f"Cover lookup failed ({e}); adding the book without one.")
        return ''
    for doc in docs:
        if doc.get('cover_i'):
            return f"https://covers.openlibrary.org/b/id/{doc['cover_i']}-L.jpg"
    print("No cover found on Open Library; adding the book without one.")
    return ''


def main():
    book_id = parse_book_id(field('LINK'))
    if book_id in gr.load_existing_ids(gr.OUTPUT_FILE):
        raise SystemExit(f"Book {book_id} is already in {gr.OUTPUT_FILE}.")

    title, author = field('TITLE'), field('AUTHOR')
    if not title or not author:
        raise SystemExit("Title and author are required.")
    read = parse_read_date(field('READ'))
    rating = field('RATING')
    image = field('COVER')
    if image and not re.fullmatch(r'https://[^\s"\'<>#]+', image):
        raise SystemExit("The cover should be an https:// image link.")

    book = {
        'gr_id': book_id,
        'title': title,
        'author': f'"{gr.yaml_str(last_name_first(author))}"',
        'rating': rating if rating in ('1', '2', '3', '4', '5') else '0',
        'read': read,
        'image': image or find_cover(title, author),
        'review': field('REVIEW'),
    }
    with open(gr.OUTPUT_FILE, encoding='utf-8') as f:
        existing = f.read()
    entry = '\n'.join(gr.format_book(book))
    with open(gr.OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(entry + '\n' + existing)
    print(f"Added:\n{entry}")


if __name__ == '__main__':
    main()
