"""
Standalone Verification & Edge-Case Demonstration Script
The "Data Wrangler" Analytics Tool Mini-Project
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""

from data_wrangler import (
    SYSTEM_CONFIG,
    RAW_USER_DATA,
    initialize_config,
    parse_raw_users,
    process_user_lists,
    analyze_email_domains,
    build_user_summaries,
)


def verify_pipeline() -> None:
    # 1. Verify Tuple immutability & unpacking
    max_rec, role, version = initialize_config(SYSTEM_CONFIG)
    assert (max_rec, role, version) == (100, "Guest", "v1.2")

    # 2. Verify string parsing & deduplication (Alice duplicate removed)
    records = parse_raw_users(RAW_USER_DATA, max_records=max_rec)
    assert len(records) == 8, f"Expected 8 unique records, got {len(records)}"

    # 3. Verify list comprehension filtering invalid/blank emails (Diana & Henry excluded)
    all_names, valid_email_names = process_user_lists(records)
    assert len(all_names) == 8
    assert "Diana" not in valid_email_names
    assert "Henry" not in valid_email_names
    assert len(valid_email_names) == 6

    # 4. Verify set intersection and difference for domain filtering
    unique_domains, flagged, trusted = analyze_email_domains(records)
    assert flagged == {"spamdomain.org", "tempmail.net"}
    assert trusted == {"gmail.com", "mail.com", "yahoo.com"}

    # 5. Verify final dictionaries and over-25 categorization
    age_map, over_25_map = build_user_summaries(records, trusted)
    assert age_map == {"Alice": 28, "Bob": 24, "Charlie": 31, "Frank": 25}
    assert over_25_map == {
        "Alice": True,
        "Bob": False,
        "Charlie": True,
        "Frank": False,
    }

    print("\n[ALL VERIFICATION ASSERTIONS PASSED SUCCESSFULLY]")


if __name__ == "__main__":
    verify_pipeline()
