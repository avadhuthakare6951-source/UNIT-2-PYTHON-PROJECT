# UNIT-2-PYTHON-PROJECT
Data Wrangler is a Python tool that cleans and analyzes messy user data. It uses strings, lists, tuples, sets, and dictionaries to format names and emails, organize records, find duplicates, check valid emails, detect banned domains, categorize ages, and generate a statistical summary. It demonstrates core Python data-handling skills
**TWO PROJECT IN THIS UNIT 2:DATA WRANGLER ANALYTICS TOOL
2.2 SMART LIBRARY MANAGEMENT SYSTEM 
PROJECT TITLE: THE "DATA WRANGLER" ANALYTICS TOOL
Author: Avadhut Thakare
PRN: 2126UMLM1174
Platform: Python (Google Colab / Jupyter Notebook)
========================================================================
1. PROJECT OVERVIEW
========================================================================
The "Data Wrangler" Analytics Tool is a foundational Python data engineering and analytics script designed to ingest, sanitize, structure, and analyze raw, unstructured, and messy user records. In real-world data pipelines, incoming data frequently suffers from inconsistent capitalization, extraneous whitespace, duplicate entries, invalid or missing fields, and unverified domains. This tool demonstrates how Python's core built-in data structures—Strings, Lists, Tuples, Sets, and Dictionaries—work together to transform raw text into actionable business insights without relying on external libraries.
========================================================================
2. OBJECTIVE
To design and implement a modular Python script capable of:
Parsing and cleaning raw multi-line string datasets.
Standardizing text formatting and enforcing proper data types.
Filtering valid records and managing mutable collections using lists.
Storing immutable system configurations and structured records using tuples.
Deduplicating domains and identifying security/spam risks using set operations.
Mapping user attributes and categorizing demographics using dictionaries.
Generating an automated summary report and key statistical metrics.
========================================================================
3. STEP-BY-STEP ARCHITECTURAL BREAKDOWN
Module 1: Strings and String Methods (Data Ingestion & Cleaning)
Input: A multi-line raw string containing 7 simulated user records (Name, Email, Age) with irregular spacing, mixed casing (e.g., "PRIYA", "Rahul@Outlook.com"), duplicate entries ("Rahul"), and missing email fields ("Karan").
Processing:
Uses .split("\n") to separate individual lines and .strip() to remove leading/trailing whitespace and blank lines.
Splits each record by comma delimiters (,).
Applies .title() to standardize names (e.g., "PRIYA" -> "Priya") and .lower() to normalize email addresses.
Casts age strings into integers (int(age)) and stores each cleaned record as a tuple inside a master list (cleaned_data).
Module 2: Lists and List Comprehensions (Collection Management & Filtering)
Extracts all user names into a mutable list (user_names) via a list comprehension.
Demonstrates dynamic list mutations using .append("Sahil"), .remove("Sahil"), and alphabetical ordering with .sort().
Uses a conditional list comprehension (if "@" in user[1]) to filter out incomplete records (such as Karan's missing email) and isolate users with valid email addresses (valid_email_users).
Module 3: Tuples (Immutable Configurations & Record Integrity)
Defines a constant configuration tuple CONFIG = (200, "Student", "v2.0") representing maximum user capacity, default role, and tool version.
Demonstrates tuple unpacking (max_users, default_role, version = CONFIG) for clean variable assignment.
Uses the .count() method on a sample technology tuple to illustrate frequency querying on immutable sequences.
Module 4: Sets and Set Methods (Deduplication & Domain Filtering)
Employs a set comprehension to extract unique email domains from valid email addresses (outlook.com, yahoo.com, gmail.com, spam.com), automatically eliminating duplicates.
Cross-references extracted domains against a predefined banned_domains set ({"spam.com", "fake.com"}):
Uses .intersection() to flag suspicious/banned domains found in the dataset (spam.com).
Uses .difference() to isolate verified, safe email domains.
Module 5: Dictionaries (Key-Value Mapping & Demographic Classification)
Constructs a user_ages dictionary mapping unique user names to their respective ages (naturally deduplicating repeated entries like "Rahul").
Uses a dictionary comprehension ({name: age > 25 for name, age in user_ages.items()}) to evaluate boolean demographic flags indicating whether each user is over 25 years old.
Module 6 & 7: Final User Summary & Statistical Report
Iterates through the processed dictionaries to print a cleanly aligned, formatted table displaying each unique user's Name, Age, and Age Category ("Over 25" vs. "25 or Under").
Outputs an executive statistical summary reporting Total Records (7), Unique Users (6), Users With Valid Emails (6), Unique Email Domains (4), and Banned Domains Found (1).
========================================================================
4. KEY OUTCOMES & SIGNIFICANCE
This project illustrates a complete Extract-Transform-Load (ETL) micro-pipeline in pure Python. By selecting the optimal data structure for each stage—tuples for fixed records, lists for ordered transformations, sets for uniqueness and membership testing, and dictionaries for fast key-value lookups—the script achieves high readability, data integrity, and computational

# Smart Library Management System (Unit 2)

**Student:** Avadhut Shivaji Thakare | **PRN:** 2126umlm1174  
**Institution:** Sanjivani University | **Course:** 26UAMES101  
**Module:** Unit 2 – Data Structures and Collection Management

## Overview
A modular Python implementation of a **Smart Library Management System** demonstrating the practical use of all five built-in Python data structures (`list`, `dict`, `tuple`, `set`, `str`) for catalogue management, 13-digit ISBN validation, duplicate prevention, case-insensitive title search, and collection analytics.
UNIT 2: MINI PROJECT
Smart_Library_Management_System_Unit2
├── smart_library_system.py         # Main application with CRUD & analytics
├── data_structures_demo.py         # Standalone demo of String, List, Tuple, Set & Dict
├── docs/
│   ├── problem_statement.md        # Section 1: Business Problem Statement
│   ├── requirements.md             # Section 2: Software Requirement Specification
│   ├── algorithms.md               # Section 3: Step-by-step Algorithm Design
│   ├── flowcharts/
│   │   └── library_flowcharts.md   # Section 4: Structured Flowcharts
│   └── pseudocode.md               # Section 5: Formal Pseudocode
├── tests/
│   └── test_cases.md               # Section 7: Testing & Debugging Report
└── README.md                       # Repository Overview & Setup Guide
```
## How to Run
```bash
python smart_library_system.py
python data_structures_demo.py
```
