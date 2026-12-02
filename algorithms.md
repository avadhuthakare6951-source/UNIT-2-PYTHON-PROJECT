# 3. Algorithm Design

## 3.1 Immutable Configuration Unpacking (`initialize_config`)
1. Start.
2. Receive `SYSTEM_CONFIG` tuple `(100, "Guest", "v1.2", "Guest")`.
3. Unpack elements into `max_records`, `default_role`, `app_version`, and placeholder `_`.
4. Compute `config_tuple.count("Guest")` and `config_tuple.index("v1.2")`.
5. Print unpacked configuration and return `(max_records, default_role, app_version)`.
6. Stop.

## 3.2 String Parsing, Cleaning & Deduplication (`parse_raw_users`)
1. Start.
2. Strip leading/trailing whitespace from `raw_text` and split on `"\n"` into lines.
3. Initialize empty `cleaned_records` list and `seen_records` set.
4. For each line (up to `max_records`):
   - Strip whitespace; skip empty lines.
   - Split by `","` and strip each token.
   - Standardize name with `.title()`, email with `.lower()`, and parse integer age.
   - Check `(clean_name, clean_email, clean_age)` in `seen_records`; if present, log duplicate and skip.
   - Add tuple key to `seen_records` and append structured dictionary to `cleaned_records`.
5. Return `cleaned_records`.
6. Stop.

## 3.3 List Filtering, Set Domain Filtering & Dictionary Categorization
1. Start.
2. Populate `all_user_names` list via `.append()` and filter `valid_email_users` via List Comprehension checking `'@'` and `'.'`.
3. Demonstrate `.append()`, `.sort()`, and `.remove()` on an audit copy of the user list.
4. Extract unique domains into `unique_domains` set; compute `flagged_banned = unique_domains.intersection(banned_domains)` and `trusted_domains = unique_domains.difference(banned_domains)`.
5. Filter verified records whose domain belongs to `trusted_domains`.
6. Build `user_age_map = {rec["name"]: rec["age"] ...}` and `is_over_25_map = {name: (age > 25) for name, age in user_age_map.items()}`.
7. Iterate over `is_over_25_map.items()` to print the formatted summary report and average verified age.
8. Stop.
