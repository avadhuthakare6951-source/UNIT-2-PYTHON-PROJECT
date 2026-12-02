# 5. Pseudocode

```text
FUNCTION ValidateISBN(isbn_str)
  digits_only <- REMOVE_HYPHENS(TRIM(isbn_str))
  RETURN IS_NUMERIC(digits_only) AND LENGTH(digits_only) = 13
END FUNCTION

FUNCTION AddBook(book_id, title, author, publisher, category, isbn_tuple, price, shelf)
  clean_id <- UPPERCASE(TRIM(book_id))
  FOR EACH book IN library DO
    IF book.book_id = clean_id THEN
      DISPLAY "[ERROR] Book ID " + clean_id + " already exists."
      RETURN False
    END IF
  END FOR

  new_book <- DICTIONARY {
    book_id: clean_id,
    title: TITLE_CASE(TRIM(title)),
    author: TITLE_CASE(TRIM(author)),
    publisher: TRIM(publisher),
    category: TITLE_CASE(TRIM(category)),
    isbn: isbn_tuple,
    available: True,
    price: FLOAT(price),
    shelf_number: UPPERCASE(TRIM(shelf))
  }
  APPEND new_book TO library
  DISPLAY "[SUCCESS] Added " + new_book.title
  RETURN True
END FUNCTION

FUNCTION GenerateSummaryReport()
  total_books <- LENGTH(library)
  available_count <- COUNT(book IN library WHERE book.available = True)
  borrowed_count <- total_books - available_count
  unique_cats <- SORT(SET(book.category FOR book IN library))
  unique_authors <- SET(book.author FOR book IN library)
  total_value <- SUM(book.price FOR book IN library)
  DISPLAY total_books, available_count, borrowed_count, unique_cats, LENGTH(unique_authors), total_value
END FUNCTION
```
