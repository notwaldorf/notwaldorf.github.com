#!/usr/bin/env python3
"""
Add new books to the top of _data/books.yaml, from the "Import books" workflow.

Goodreads puts a bot check in front of the shelf, so the Actions runner can't read
it. Instead, goodreads-bookmarklet.js runs in a signed-in browser on the shelf page
and copies the latest books as JSON, which arrives here as BOOKS_JSON.
Books already in the file (matched by gr_id) are never overwritten.
"""

import importlib.util
import json
import os
import re

# parse-goodreads.py has a dash in its name, so a plain import doesn't work.
_spec = importlib.util.spec_from_file_location(
    'parse_goodreads', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parse-goodreads.py'))
gr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gr)


def to_book(raw):
    def get(name):
        return gr.clean_html(str(raw.get(name) or ''))

    if not re.fullmatch(r'\d+', get('id')) or not get('title') or not get('author'):
        raise SystemExit(f"This book is missing its ID, title or author: {raw}")
    rating = get('rating')
    image = re.sub(r'\._S[XY]\d+_(?=\.\w+$)', '', get('image'))  # full-size cover
    return {
        'gr_id': get('id'),
        # Strip series info like "(Series Name, #1)"
        'title': re.sub(r'\s*\([^)]*#\d+[^)]*\)\s*$', '', get('title')).strip(),
        'author': get('author'),
        'rating': rating if rating in ('1', '2', '3', '4', '5') else '0',
        'read': gr.parse_date(get('read')),
        'image': image if re.fullmatch(r'https://[^\s"\'<>#]+', image) else '',
        'review': get('review'),
    }


def main():
    try:
        raw_books = json.loads(os.environ.get('BOOKS_JSON', ''))
        books = [to_book(raw) for raw in raw_books]
    except (ValueError, TypeError, AttributeError):
        raise SystemExit("That isn't the text from the bookmarklet, or it was cut off. "
                         "Run the bookmarklet on your shelf again and paste the result.")
    if not books:
        raise SystemExit("The pasted list has no books in it.")
    if not any(raw.get('rating') for raw in raw_books):
        raise SystemExit("None of these books has a rating, so the bookmarklet probably "
                         "misread the page. Nothing was added.")

    seen = gr.load_existing_ids(gr.OUTPUT_FILE)
    new = []
    for b in books:
        if b['gr_id'] not in seen:
            seen.add(b['gr_id'])
            new.append(b)
    print(f"Received {len(books)} books, {len(new)} new")
    for b in new:
        print(f"  {b['gr_id']}: {b['title']} by {b['author']} (read {b['read'] or 'no date'})")
    if not new:
        return

    with open(gr.OUTPUT_FILE, encoding='utf-8') as f:
        existing = f.read()
    entries = '\n'.join(line for b in new for line in gr.format_book(b))
    with open(gr.OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(entries + '\n' + existing)


if __name__ == '__main__':
    main()
