"""
Smart Library Management System
Unit 2: Data Structures and Collection Management - Structured Python Source Code
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174 | Institution: Sanjivani University
Course: 26UAMES101
"""

# ==============================================================================
# SECTION 1: MASTER CATALOGUE DATA STORE (List of Book Dictionaries)
# ==============================================================================
library = [
    {
        "book_id": "B1001",
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "publisher": "Charles Scribner's Sons",
        "category": "Fiction",
        "isbn": ("978", "0743273565"),  # Tuple: fixed 2-part ISBN
        "available": True,
        "price": 499.00,
        "shelf_number": "A-14"
    },
    {
        "book_id": "B1002",
        "title": "Dune",
        "author": "Frank Herbert",
        "publisher": "Chilton Books",
        "category": "Sci-Fi",
        "isbn": ("978", "0441172719"),
        "available": True,
        "price": 650.00,
        "shelf_number": "B-02"
    },
    {
        "book_id": "B1003",
        "title": "1984",
        "author": "George Orwell",
        "publisher": "Secker & Warburg",
        "category": "Fiction",
        "isbn": ("978", "0451524935"),
        "available": False,
        "price": 350.00,
        "shelf_number": "A-18"
    },
    {
        "book_id": "B1004",
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "publisher": "No Starch Press",
        "category": "Programming",
        "isbn": ("978", "1593279288"),
        "available": True,
        "price": 1200.00,
        "shelf_number": "C-05"
    }
]


# ==============================================================================
# SECTION 2: INPUT VALIDATION HELPER (String Processing)
# ==============================================================================
def validate_isbn(isbn_str):
    """Checks whether an ISBN string has exactly 13 digits."""
    # Step 1: Remove hyphens and surrounding spaces
    digits_only = isbn_str.replace("-", "").strip()
    # Step 2: Confirm all remaining characters are numbers and length is 13
    return digits_only.isdigit() and len(digits_only) == 13


# ==============================================================================
# SECTION 3: CORE BOOK MANAGEMENT OPERATIONS (CRUD)
# ==============================================================================
def add_book(book_id, title, author, publisher, category, isbn_tuple, price, shelf):
    """Adds a new book record to the library list if the Book ID is unique."""
    # Step 1: Standardize the Book ID format
    clean_id = book_id.strip().upper()

    # Step 2: Check existing records to prevent duplicate Book IDs
    for book in library:
        if book["book_id"] == clean_id:
            print(f"[ERROR] Book ID {clean_id} already exists.")
            return False

    # Step 3: Build a clean Dictionary record for the new book
    new_book = {
        "book_id": clean_id,
        "title": title.strip().title(),
        "author": author.strip().title(),
        "publisher": publisher.strip(),
        "category": category.strip().title(),
        "isbn": isbn_tuple,
        "available": True,
        "price": float(price),
        "shelf_number": shelf.strip().upper()
    }

    # Step 4: Append the new dictionary to the master library list
    library.append(new_book)
    print(f"[SUCCESS] Added '{new_book['title']}' ({clean_id}).")
    return True


def search_by_title(search_text):
    """Finds all books whose title contains the search text (case-insensitive)."""
    # Step 1: Convert query to lowercase for case-insensitive comparison
    query = search_text.strip().lower()

    # Step 2: Collect matching book dictionaries into a list
    matches = [book for book in library if query in book["title"].lower()]

    # Step 3: Display results or a clear not-found message
    if not matches:
        print("Book Not Found.")
        return []

    for book in matches:
        status = "Available" if book["available"] else "Borrowed"
        print(f"ID: {book['book_id']} | {book['title']} by {book['author']} [{status}]")
    return matches


def update_book_status(book_id, is_available):
    """Updates whether a book is available (True) or borrowed (False)."""
    clean_id = book_id.strip().upper()
    for book in library:
        if book["book_id"] == clean_id:
            book["available"] = is_available
            print(f"[UPDATED] '{book['title']}' availability set to {is_available}.")
            return True
    print("Book Not Found.")
    return False


# ==============================================================================
# SECTION 4: ANALYTICS, DEDUPLICATION & REPORTING
# ==============================================================================
def get_unique_categories():
    """Returns a Set of unique categories (automatically removes duplicates)."""
    return {book["category"] for book in library}


def get_unique_authors():
    """Returns a Set of unique authors in the library."""
    return {book["author"] for book in library}


def count_available_books():
    """Counts how many books currently have available == True."""
    return sum(1 for book in library if book["available"])


def sort_books_alphabetically():
    """Extracts all book titles into a List and sorts them alphabetically."""
    titles = [book["title"] for book in library]
    titles.sort()
    return titles


def generate_summary_report():
    """Displays a formatted summary combining Lists, Sets, and Dictionaries."""
    total_books = len(library)
    available_count = count_available_books()
    borrowed_count = total_books - available_count
    unique_cats = sorted(get_unique_categories())
    total_value = sum(book["price"] for book in library)

    print("\n" + "=" * 55)
    print("SMART LIBRARY MANAGEMENT SYSTEM ANALYTICS REPORT")
    print("=" * 55)
    print(f"Total Books in Catalogue : {total_books}")
    print(f"Available Books          : {available_count}")
    print(f"Borrowed Books           : {borrowed_count}")
    print(f"Unique Categories (Set)  : {', '.join(unique_cats)}")
    print(f"Unique Authors (Set)     : {len(get_unique_authors())}")
    print(f"Total Inventory Value    : INR {total_value:,.2f}")
    print("=" * 55)


# ==============================================================================
# SECTION 5: MAIN EXECUTION & TEST VERIFICATION
# ==============================================================================
if __name__ == "__main__":
    # Test 1: Generate initial inventory report
    generate_summary_report()

    # Test 2: Add a valid new book and attempt a duplicate ID
    print("\n--- Test 2: Adding Books ---")
    add_book(
        "B1005",
        "clean code",
        "robert c. martin",
        "Prentice Hall",
        "Programming",
        ("978", "0132350884"),
        1450.00,
        "C-08"
    )
    add_book(
        "B1001",
        "Duplicate Entry",
        "Author",
        "Publisher",
        "Fiction",
        ("978", "0000000000"),
        100.00,
        "A-01"
    )

    # Test 3: Search for a book using lowercase text
    print("\n--- Test 3: Case-Insensitive Search ---")
    search_by_title("dune")

    # Test 4: Display sorted list of all book titles
    print("\n--- Test 4: Alphabetical Title List ---")
    print(sort_books_alphabetically())
