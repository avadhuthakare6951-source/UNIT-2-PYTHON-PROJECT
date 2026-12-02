"""
Part 2: Data Structure Methods Demonstration (data_structures_demo.py)
Unit 2: Data Structures and Collection Management
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174 | Institution: Sanjivani University
Course: 26UAMES101
"""

# 1. STRINGS: Cleaning and validating text data
raw_title = "  the pragmatic programmer  "
clean_title = raw_title.strip().title()
isbn_str = "978-0-13-595705-9"
is_valid = isbn_str.replace("-", "").isdigit()
print(f"1. String Demo -> Title: '{clean_title}' | Valid ISBN: {is_valid}")

# 2. LISTS: Adding, inserting, and sorting an ordered book shelf
shelf_books = ["1984", "Dune", "Emma"]
shelf_books.append("Atomic Habits")
shelf_books.insert(1, "Sapiens")
shelf_books.sort()
print(f"2. List Demo -> Sorted Shelf: {shelf_books}")

# 3. TUPLES: Packing and unpacking immutable publication records
isbn_tuple = ("978", "0135957059")
pub_details = (2019, "20th Anniversary Edition", "Addison-Wesley")
prefix, code = isbn_tuple
print(f"3. Tuple Demo -> Prefix: {prefix}, Code: {code}, Year: {pub_details[0]}")

# 4. SETS: Finding common and distinct readers using set operations
fiction_readers = {"Avadhut", "Rohan", "Sneha"}
tech_readers = {"Avadhut", "Priya", "Karan"}
print(f"4. Set Demo -> All Readers (Union): {fiction_readers | tech_readers}")
print(f"               Both Genres (Intersection): {fiction_readers & tech_readers}")
print(f"               Only Fiction (Difference): {fiction_readers - tech_readers}")

# 5. DICTIONARIES: Storing and updating labelled book fields
book_record = {
    "book_id": "B201",
    "title": clean_title,
    "author": "Andrew Hunt & David Thomas",
    "category": "Programming",
    "available": True
}
book_record.update({"available": False, "borrower": "Avadhut"})
print(f"5. Dict Demo -> {book_record.get('title')} | Available: {book_record['available']}")
