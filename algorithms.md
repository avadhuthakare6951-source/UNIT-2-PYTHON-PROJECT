# 3. Algorithm Design

## 3.1 Validate 13-Digit ISBN (`validate_isbn`)
1. Start
2. Input `isbn_str`
3. Remove hyphens (`"-"`) and strip leading/trailing whitespace to obtain `digits_only`
4. Check if `digits_only.isdigit()` is `True` AND `len(digits_only) == 13`
5. Return boolean result (`True` or `False`)
6. Stop

## 3.2 Add a New Book (`add_book`)
1. Start
2. Input `book_id`, `title`, `author`, `publisher`, `category`, `isbn_tuple`, `price`, `shelf`
3. Normalize `clean_id = book_id.strip().upper()`
4. Iterate through `library`: if any `book["book_id"] == clean_id`, print duplicate error and return `False`
5. Construct `new_book` dictionary with formatted strings, `isbn_tuple`, `available = True`, and `float(price)`
6. Append `new_book` to `library`, print success message, and return `True`
7. Stop

## 3.3 Case-Insensitive Title Search (`search_by_title`)
1. Start
2. Input `search_text` and normalize `query = search_text.strip().lower()`
3. Filter `library` into `matches` where `query in book["title"].lower()`
4. If `matches` is empty, print `"Book Not Found."` and return empty list
5. Otherwise, iterate through `matches` and print ID, title, author, and status (`Available`/`Borrowed`)
6. Return `matches`
7. Stop

## 3.4 Update Book Availability (`update_book_status`)
1. Start
2. Input `book_id` and `is_available` (`True` or `False`)
3. Normalize `clean_id = book_id.strip().upper()`
4. Search `library` for `book["book_id"] == clean_id`
5. If found, set `book["available"] = is_available`, print confirmation, and return `True`
6. Otherwise, print `"Book Not Found."` and return `False`
7. Stop

## 3.5 Generate Summary Analytics Report (`generate_summary_report`)
1. Start
2. Compute `total_books = len(library)` and `available_count = count_available_books()`
3. Compute `borrowed_count = total_books - available_count`
4. Extract unique categories using a set `{book["category"] for book in library}` and sort them
5. Extract unique authors using a set `{book["author"] for book in library}`
6. Compute `total_value = sum(book["price"] for book in library)`
7. Print formatted analytics report
8. Stop
