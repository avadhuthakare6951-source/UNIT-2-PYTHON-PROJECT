# 4. Flowchart Representation

## 4.1 Add Unique Book (`add_book`)
```text
[ START ]
    |
Input book_id, title, author, publisher, category, isbn_tuple, price, shelf
    |
clean_id = book_id.strip().upper()
    |
<clean_id already exists in library?>
    Yes --> Print "[ERROR] Book ID already exists" --> Return False --> [ END ]
    No  |
        v
Build new_book Dictionary (available = True, price = float(price))
    |
Append new_book to library List
    |
Print "[SUCCESS] Added book"
    |
Return True
    |
[ END ]
```

## 4.2 Analytics & Deduplication Report (`generate_summary_report`)
```text
[ START ]
    |
total_books = len(library)
available_count = count_available_books()
borrowed_count = total_books - available_count
    |
unique_cats = sorted({book["category"] for book in library})
unique_authors = {book["author"] for book in library}
total_value = sum(book["price"] for book in library)
    |
Print Formatted Analytics Summary (Counts, Categories, Authors, INR Value)
    |
[ END ]
```
