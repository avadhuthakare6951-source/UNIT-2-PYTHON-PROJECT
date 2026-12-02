# 2. Software Requirement Specification (SRS)

## 2.1 Functional Requirements
1. **Strings and String Methods:** The system shall ingest a raw multi-line user dataset and clean whitespace, casing, and field delimiters using `.strip()`, `.split()`, `.lower()`, and `.title()`.
2. **Lists and Comprehensions:** The system shall store cleaned user names in a `list`, generate a filtered `list` of users with valid email addresses via a List Comprehension, and demonstrate `.append()`, `.sort()`, and `.remove()`.
3. **Tuples and Unpacking:** The system shall define an immutable `tuple` (`SYSTEM_CONFIG`) for system parameters, unpack its values into distinct variables, and demonstrate `.count()` and `.index()`.
4. **Sets and Set Operations:** The system shall extract unique email domains into a `set` and compare them against a `banned_domains` set using `.intersection()` and `.difference()`.
5. **Dictionaries and Comprehensions:** The system shall build a `dict` mapping cleaned user names to integer ages, derive a boolean categorization `dict` (`age > 25`) via Dictionary Comprehension, and iterate through `.items()` to print a formatted statistical summary.
6. **Terminal Deliverable:** Executing `python data_wrangler.py` shall print clearly labeled sections for every processing stage.

## 2.2 Non-Functional Requirements
- **Zero External Dependencies:** Implemented strictly with standard Python 3.8+ built-in data types (`str`, `list`, `tuple`, `set`, `dict`).
- **Data Integrity:** Duplicate records, malformed emails, and banned domains are deterministically filtered before generating final user summaries.
- **Readability & Maintainability:** Each data structure stage is encapsulated in a dedicated, type-annotated function with clear terminal section headers.
