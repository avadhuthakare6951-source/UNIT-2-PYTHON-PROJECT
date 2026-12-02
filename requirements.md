# 2. Software Requirement Specification (SRS)

## 2.1 Functional Requirements
1. **Master Catalogue Storage:** Store book records in a dynamic `list` of `dict` objects containing `book_id`, `title`, `author`, `publisher`, `category`, immutable `isbn` (`tuple`), `available` (`bool`), `price` (`float`), and `shelf_number` (`str`).
2. **ISBN Validation:** Verify via `validate_isbn()` that cleaned ISBN strings contain exactly 13 numeric digits.
3. **Add Unique Book (`add_book`):** Normalize IDs (`strip().upper()`), reject duplicate `book_id` entries, format title/author/category strings, and append new records.
4. **Case-Insensitive Search (`search_by_title`):** Match substrings regardless of letter casing and display availability status (`Available` or `Borrowed`).
5. **Status Update (`update_book_status`):** Toggle `available` status (`True`/`False`) for valid Book IDs.
6. **Analytics & Reporting (`generate_summary_report`):** Compute total, available, and borrowed book counts, deduplicated categories and authors via `set` comprehensions, alphabetically sorted titles via `list.sort()`, and total INR catalogue valuation.

## 2.2 Non-Functional Requirements
- **Data Integrity:** Immutable tuples protect ISBN identifiers; uppercase normalization prevents duplicate ID bypasses.
- **Accuracy:** Set deduplication guarantees accurate unique category and author counts.
- **Modularity:** Clear separation between data store, string validation, CRUD functions, analytics, and verification tests.
- **Maintainability:** Well-documented functions with inline comments explaining data structure choices.
