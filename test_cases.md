# 7. Testing & Debugging Report

## Test Matrix (12 Cases)

| # | Test Case Action | Test Input | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Tuple Unpacking Verification | `initialize_config(SYSTEM_CONFIG)` | Unpacks `(100, "Guest", "v1.2")` cleanly | Pass — exact values unpacked |
| 2 | Tuple `.count()` & `.index()` | `SYSTEM_CONFIG.count("Guest")`, `.index("v1.2")` | Returns `2` and `2` | Pass — tuple methods verified |
| 3 | Whitespace & Case Normalization | `"  ALICE , alice@gmail.com , 28 "` | Name `"Alice"`, email `"alice@gmail.com"` | Pass — `.strip()`, `.title()`, `.lower()` verified |
| 4 | Duplicate Record Removal | Second `"ALICE , alice@gmail.com , 28"` row | Skipped via `seen_records` set check | Pass — duplicate eliminated |
| 5 | Invalid Email Filtering | `"diana , invalid_email_format , 22"` | Excluded from `valid_email_users` list | Pass — list comprehension filtered |
| 6 | Blank Email Filtering | `"henry ,   , 34"` | Excluded from `valid_email_users` list | Pass — empty email rejected |
| 7 | List Mutation Methods | `.append("Zara")`, `.sort()`, `.remove("Zara")` | Mutates and restores sorted list accurately | Pass — all 3 list methods verified |
| 8 | Unique Domain Extraction | Valid emails across dataset | Extracts `{'gmail.com', 'mail.com', 'yahoo.com', 'spamdomain.org', 'tempmail.net'}` | Pass — deduplicated set created |
| 9 | Banned Domain Intersection | `unique_domains.intersection(banned_domains)` | Identifies `{'spamdomain.org', 'tempmail.net'}` | Pass — banned domains flagged |
| 10 | Trusted Domain Difference | `unique_domains.difference(banned_domains)` | Retains `{'gmail.com', 'mail.com', 'yahoo.com'}` | Pass — trusted domains isolated |
| 11 | Over-25 Dictionary Comprehension | `{name: (age > 25) ...}` on verified users | `Alice: True, Bob: False, Charlie: True, Frank: False` | Pass — boundary `25` mapped to `False` |
| 12 | End-to-End Verification Script | Run `python data_structures_demo.py` | Passes all assertions with exit code `0` | Pass — zero runtime errors |

## Sample Console Verification Output

```text
====================================================================
SECTION 1: SYSTEM CONFIGURATION (TUPLES & UNPACKING)
====================================================================
Raw Configuration Tuple : (100, 'Guest', 'v1.2', 'Guest')
Unpacked Max Records    : 100
Unpacked Default Role   : Guest
Unpacked App Version    : v1.2
Count of 'Guest' Role   : 2
Index of 'v1.2'         : 2

====================================================================
SECTION 5: DICTIONARIES, COMPREHENSIONS & .items() SUMMARY
====================================================================
Verified User-Age Mapping : {'Alice': 28, 'Bob': 24, 'Charlie': 31, 'Frank': 25}
Over-25 Category Mapping  : {'Alice': True, 'Bob': False, 'Charlie': True, 'Frank': False}

--- Final Formatted User Statistical Report ---
User: Alice      | Age: 28  | Over 25: True  | Senior Tier (>25)
User: Bob        | Age: 24  | Over 25: False | Standard Tier (<=25)
User: Charlie    | Age: 31  | Over 25: True  | Senior Tier (>25)
User: Frank      | Age: 25  | Over 25: False | Standard Tier (<=25)

Total Verified Users: 4 | Average Age: 27.00 years
```

## Errors Identified & Resolved During Development
1. **Strict Inequality on Age Threshold (`age > 25`):** Users aged exactly `25` (such as `Frank`) must evaluate to `False` per the requirement ("`True` if they are over 25, or `False` otherwise"). Verified `age > 25` rather than `age >= 25`.
2. **Malformed Email Domain Splitting:** Calling `email.split("@")[1]` directly on entries without `@` (like `"invalid_email_format"` or blank strings) raises `IndexError`. Resolved by guarding domain extraction with `"@" in email and "." in email.split("@")[-1]`.
3. **Duplicate Rows Before Domain Filtering:** Duplicate raw lines with extra spaces (e.g., `"  ALICE , alice@gmail.com , 28 "`) would bypass raw string comparison. Normalized fields first and checked canonical `(clean_name, clean_email, clean_age)` tuples against `seen_records`.
