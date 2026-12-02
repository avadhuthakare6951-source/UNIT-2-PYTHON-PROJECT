# 4. Flowchart Representation

Terminals use `[ START / END ]`, decision points use `< Decision? >`, and processing steps appear in plain text.

## 4.1 String Cleaning & Deduplication Pipeline (`parse_raw_users`)

```text
[ START ]
    |
    v
Unpack SYSTEM_CONFIG tuple (max_records, default_role, app_version)
    |
    v
Split RAW_USER_DATA by newline ('\n')
    |
    v
< More lines remaining (within max_records) ? >  <---------------+
    |-- No  --> Return cleaned_records --> [ END ]               |
    |                                                            |
    |-- Yes --> Strip line and split by comma (',')              |
    v                                                            |
Normalize Name (.title()), Email (.lower()), Age (int)           |
    |                                                            |
    v                                                            |
< Tuple (name, email, age) already in seen_records ? >           |
    |-- Yes --> Log duplicate skipped ---------------------------+
    |                                                            |
    |-- No  --> Add to seen_records & append to cleaned_records -+
```

## 4.2 Set Domain Filtering & Dictionary Categorization Pipeline

```text
[ START ]
    |
    v
Filter valid_email_users via List Comprehension
    |
    v
Extract unique_domains Set & define banned_domains Set
    |
    v
Compute flagged = unique_domains.intersection(banned_domains)
Compute trusted = unique_domains.difference(banned_domains)
    |
    v
Filter records whose domain is in trusted
    |
    v
Build user_age_map {name: age} & is_over_25_map {name: age > 25}
    |
    v
Iterate over is_over_25_map.items() & print formatted summary
    |
    v
[ END ]
```
