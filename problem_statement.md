# 1. Business Problem Statement

A college library managing a growing collection of academic and fiction titles needs more than flat lists to prevent data corruption, duplicate book IDs, malformed ISBN entries, and redundant category reporting.

The librarian requires a structured Python application built around core collection data structures that can:
- Store book records dynamically in a master list of labelled dictionaries
- Protect 2-part 13-digit ISBN codes from accidental edits using immutable tuples
- Clean and validate user-entered titles, IDs, and ISBN strings
- Prevent duplicate Book ID entries and support case-insensitive title searches
- Track real-time borrowing availability and shelf locations
- Generate deduplicated category/author analytics and total inventory valuations using sets
