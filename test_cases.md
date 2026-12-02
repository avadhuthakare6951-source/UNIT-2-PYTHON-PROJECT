# 7. Testing and Debugging Report

## 7.1 Test Case Matrix

| # | Test Action | Input | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Generate initial summary report | `generate_summary_report()` | Total: 4, Available: 3, Borrowed: 1, Value: INR 2,699.00 | Pass – exact metrics computed |
| 2 | Add new valid book (`B1005`) | `"B1005"`, `"clean code"`, `"robert c. martin"`, `1450.00` | Normalized to `"Clean Code"`, added to `library`, returns `True` | Pass – added & formatted |
| 3 | Attempt duplicate Book ID | `"B1001"` (or `"b1001"`) | `[ERROR] Book ID B1001 already exists.`, returns `False` | Pass – duplicate rejected |
| 4 | Validate valid 13-digit ISBN | `"978-0-13-595705-9"` | Returns `True` | Pass – hyphens stripped & verified |
| 5 | Validate invalid ISBN length | `"978-12345"` | Returns `False` | Pass – rejected non-13-digit string |
| 6 | Case-insensitive title search (hit) | `"dune"` | Displays `ID: B1002 | Dune by Frank Herbert [Available]` | Pass – matched `"Dune"` |
| 7 | Case-insensitive title search (miss) | `"quantum"` | Prints `"Book Not Found."` and returns `[]` | Pass – handled cleanly |
| 8 | Update book status to borrowed | `"B1001"`, `False` | `available` updated to `False`, returns `True` | Pass – status toggled |
| 9 | Update status for unknown ID | `"B9999"`, `True` | Prints `"Book Not Found."` and returns `False` | Pass – handled cleanly |
| 10 | Deduplicate categories using Set | `get_unique_categories()` | `{'Fiction', 'Sci-Fi', 'Programming'}` (no duplicate `'Fiction'`) | Pass – set deduplicated |
| 11 | Sort titles alphabetically | `sort_books_alphabetically()` | `['1984', 'Clean Code', 'Dune', 'Python Crash Course', 'The Great Gatsby']` | Pass – sorted list returned |
| 12 | Run data structures demo script | `python data_structures_demo.py` | Demonstrates String, List, Tuple, Set, and Dict operations | Pass – all 5 demos verified |

## 7.2 Errors Identified and Fixed During Development
1. **Case-sensitive duplicate ID bypass:** Adding `"b1001"` alongside `"B1001"` initially bypassed duplicate detection – fixed by normalizing IDs with `.strip().upper()` before comparison.
2. **Accidental mutation of ISBN digits:** Storing ISBN as a list allowed accidental index overwrites – fixed by storing ISBN as a 2-element immutable `tuple` (`("978", "0441172719")`).
3. **Duplicate category inflation in reports:** Counting categories directly from `library` double-counted `'Fiction'` – fixed using a `set` comprehension (`{book["category"] for book in library}`).
