# 1. Business Problem Statement

**Project:** The "Data Wrangler" Analytics Tool (Data Structures Mini-Project)  
**Student:** Avadhut Shivaji Thakare | **PRN:** 2126umlm1174  
**Institution:** Sanjivani University | **Course:** 26UAMES101

## Problem Context
A technology startup has scraped raw, unstructured user records from a legacy database. The exported text suffers from inconsistent whitespace, mixed letter casing (`ALICE`, `bob`, `CHARLIE`), duplicate rows, malformed or missing email addresses, and unverified email domains (`spamdomain.org`, `tempmail.net`). Without an automated data-wrangling pipeline built on core Python data structures, downstream analytics and user onboarding workflows face duplicate profiles, invalid contact records, and inaccurate demographic segmentation.

## Core Objectives
The engineering team requires a clean, modular Python script (`data_wrangler.py`) utilizing built-in data structures—**Strings**, **Lists**, **Tuples**, **Sets**, and **Dictionaries**—that can:
1. **Store immutable configuration settings** in a Tuple (`SYSTEM_CONFIG`) and unpack them into runtime variables while demonstrating `.count()` and `.index()`.
2. **Parse and standardize raw multi-line user strings** using `.strip()`, `.split()`, `.lower()`, and `.title()`, while eliminating duplicate records.
3. **Manage cleaned and email-verified user collections** in Lists, using a List Comprehension for email validation alongside `.append()`, `.sort()`, and `.remove()`.
4. **Deduplicate and filter email domains** using Sets and Set operations (`.intersection()` and `.difference()`) against a banned-domains set.
5. **Construct structured user-age mappings and demographic flags** via Dictionaries and Dictionary Comprehensions (`True` if age > 25, `False` otherwise), printing a clearly formatted terminal report via `.items()`.
