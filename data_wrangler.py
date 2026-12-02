"""
The "Data Wrangler" Analytics Tool
Data Structures Mini-Project: Strings, Lists, Tuples, Sets, and Dictionaries
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""


# ==============================================================================
# SECTION 3: TUPLES — IMMUTABLE SYSTEM CONFIGURATION
# ==============================================================================
SYSTEM_CONFIG = (100, "Guest", "v1.2", "Guest")


def initialize_config(config_tuple: tuple) -> tuple[int, str, str]:
    """Demonstrates Tuple Unpacking and tuple methods (.count() and .index())."""
    max_records, default_role, app_version, _ = config_tuple
    guest_role_count = config_tuple.count("Guest")
    version_index = config_tuple.index("v1.2")

    print("=" * 68)
    print("SECTION 1: SYSTEM CONFIGURATION (TUPLES & UNPACKING)")
    print("=" * 68)
    print(f"Raw Configuration Tuple : {config_tuple}")
    print(f"Unpacked Max Records    : {max_records}")
    print(f"Unpacked Default Role   : {default_role}")
    print(f"Unpacked App Version    : {app_version}")
    print(f"Count of 'Guest' Role   : {guest_role_count}")
    print(f"Index of 'v1.2'         : {version_index}")
    return max_records, default_role, app_version


# ==============================================================================
# SECTION 1: STRINGS AND STRING METHODS — RAW DATA PARSING & CLEANING
# ==============================================================================
RAW_USER_DATA = """
    ALICE , alice@gmail.com , 28
    bob , bob@mail.com , 24
    CHARLIE , charlie@gmail.com , 31
    diana , invalid_email_format , 22
    EVE , eve@spamdomain.org , 29
    frank , frank@yahoo.com , 25
    ALICE , alice@gmail.com , 28
    grace , grace@tempmail.net , 27
    henry ,   , 34
"""


def parse_raw_users(raw_text: str, max_records: int = 100) -> list[dict]:
    """Cleans multi-line messy text using .strip(), .split(), .lower(), and .title()."""
    print("\n" + "=" * 68)
    print("SECTION 2: STRING CLEANING & PARSING (.strip, .split, .title, .lower)")
    print("=" * 68)

    cleaned_records = []
    seen_records = set()
    lines = raw_text.strip().split("\n")

    for line in lines[:max_records]:
        stripped_line = line.strip()
        if not stripped_line:
            continue

        parts = [part.strip() for part in stripped_line.split(",")]
        if len(parts) != 3:
            continue

        clean_name = parts[0].strip().title()
        clean_email = parts[1].strip().lower()
        age_str = parts[2].strip()

        if not age_str.isdigit():
            continue
        clean_age = int(age_str)

        record_key = (clean_name, clean_email, clean_age)
        if record_key in seen_records:
            print(f"[Duplicate Skipped] {clean_name} | {clean_email} | Age: {clean_age}")
            continue

        seen_records.add(record_key)
        cleaned_records.append(
            {
                "name": clean_name,
                "email": clean_email,
                "age": clean_age,
            }
        )
        print(f"[Cleaned Record]    Name: {clean_name:<10} | Email: {clean_email:<24} | Age: {clean_age}")

    return cleaned_records


# ==============================================================================
# SECTION 2: LISTS, LIST METHODS, AND LIST COMPREHENSIONS
# ==============================================================================
def process_user_lists(records: list[dict]) -> tuple[list[str], list[str]]:
    """Stores cleaned names in a list, filters valid emails via comprehension, and applies list methods."""
    print("\n" + "=" * 68)
    print("SECTION 3: LISTS, LIST COMPREHENSIONS & LIST METHODS")
    print("=" * 68)

    all_user_names = []
    for rec in records:
        all_user_names.append(rec["name"])

    # List comprehension: users with a valid email address ('@' and '.' after '@')
    valid_email_users = [
        rec["name"]
        for rec in records
        if "@" in rec["email"] and "." in rec["email"].split("@")[-1]
    ]

    # Demonstrate list methods: .append(), .sort(), and .remove()
    audit_names = valid_email_users.copy()
    audit_names.append("Zara")
    print(f"After .append('Zara')     : {audit_names}")

    audit_names.sort()
    print(f"After .sort()             : {audit_names}")

    audit_names.remove("Zara")
    print(f"After .remove('Zara')     : {audit_names}")
    print(f"All Cleaned User Names    : {all_user_names}")
    print(f"Valid Email User Names    : {valid_email_users}")

    return all_user_names, valid_email_users


# ==============================================================================
# SECTION 4: SETS AND SET OPERATIONS — DOMAIN DEDUPLICATION & FILTERING
# ==============================================================================
def analyze_email_domains(records: list[dict]) -> tuple[set[str], set[str], set[str]]:
    """Extracts unique domains into a set and filters banned domains using set operations."""
    print("\n" + "=" * 68)
    print("SECTION 4: SETS & SET OPERATIONS (UNIQUE & BANNED DOMAINS)")
    print("=" * 68)

    unique_domains = {
        rec["email"].split("@")[1]
        for rec in records
        if "@" in rec["email"] and "." in rec["email"].split("@")[-1]
    }

    banned_domains = {"spamdomain.org", "tempmail.net", "fakeinbox.com"}

    flagged_banned = unique_domains.intersection(banned_domains)
    trusted_domains = unique_domains.difference(banned_domains)

    print(f"Extracted Unique Domains  : {sorted(unique_domains)}")
    print(f"Configured Banned Domains : {sorted(banned_domains)}")
    print(f"Flagged (.intersection()) : {sorted(flagged_banned)}")
    print(f"Trusted (.difference())   : {sorted(trusted_domains)}")

    return unique_domains, flagged_banned, trusted_domains


# ==============================================================================
# SECTION 5: DICTIONARIES AND DICTIONARY COMPREHENSIONS
# ==============================================================================
def build_user_summaries(
    records: list[dict], trusted_domains: set[str]
) -> tuple[dict[str, int], dict[str, bool]]:
    """Maps user names to ages and categorizes users over 25 via dictionary comprehension."""
    print("\n" + "=" * 68)
    print("SECTION 5: DICTIONARIES, COMPREHENSIONS & .items() SUMMARY")
    print("=" * 68)

    # Filter out users with invalid emails or banned domains
    verified_records = [
        rec
        for rec in records
        if "@" in rec["email"] and rec["email"].split("@")[1] in trusted_domains
    ]

    # Dictionary mapping user names -> ages
    user_age_map = {rec["name"]: rec["age"] for rec in verified_records}

    # Dictionary comprehension categorizing users over 25 (True if age > 25 else False)
    is_over_25_map = {
        name: (age > 25) for name, age in user_age_map.items()
    }

    print(f"Verified User-Age Mapping : {user_age_map}")
    print(f"Over-25 Category Mapping  : {is_over_25_map}")
    print("\n--- Final Formatted User Statistical Report ---")
    for name, is_over_25 in is_over_25_map.items():
        age = user_age_map[name]
        tier_label = "Senior Tier (>25)" if is_over_25 else "Standard Tier (<=25)"
        print(f"User: {name:<10} | Age: {age:<3} | Over 25: {str(is_over_25):<5} | {tier_label}")

    if user_age_map:
        avg_age = sum(user_age_map.values()) / len(user_age_map)
        print(f"\nTotal Verified Users: {len(user_age_map)} | Average Age: {avg_age:.2f} years")

    return user_age_map, is_over_25_map


# ==============================================================================
# MAIN EXECUTION DRIVER
# ==============================================================================
def run_data_wrangler() -> None:
    max_records, _, _ = initialize_config(SYSTEM_CONFIG)
    cleaned_records = parse_raw_users(RAW_USER_DATA, max_records=max_records)
    process_user_lists(cleaned_records)
    _, _, trusted_domains = analyze_email_domains(cleaned_records)
    build_user_summaries(cleaned_records, trusted_domains)


if __name__ == "__main__":
    run_data_wrangler()
