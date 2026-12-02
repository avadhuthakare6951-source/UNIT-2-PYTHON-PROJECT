# 5. Pseudocode

```text
BEGIN DataWranglerAnalyticsTool

    CONSTANT SYSTEM_CONFIG <- (100, "Guest", "v1.2", "Guest")

    FUNCTION initialize_config(config_tuple)
        max_records, default_role, app_version, _ <- UNPACK(config_tuple)
        role_count <- config_tuple.count("Guest")
        ver_idx <- config_tuple.index("v1.2")
        DISPLAY max_records, default_role, app_version, role_count, ver_idx
        RETURN max_records, default_role, app_version
    END FUNCTION

    FUNCTION parse_raw_users(raw_text, max_records)
        cleaned_records <- []
        seen_records <- SET()
        FOR EACH line IN SPLIT(STRIP(raw_text), "\n")[0 : max_records]
            IF STRIP(line) == "" THEN CONTINUE
            parts <- [STRIP(p) FOR p IN SPLIT(line, ",")]
            clean_name <- TITLE_CASE(parts[0])
            clean_email <- LOWER_CASE(parts[1])
            clean_age <- INTEGER(parts[2])
            IF (clean_name, clean_email, clean_age) IN seen_records THEN
                DISPLAY "Duplicate Skipped"
                CONTINUE
            END IF
            ADD (clean_name, clean_email, clean_age) TO seen_records
            APPEND {name: clean_name, email: clean_email, age: clean_age} TO cleaned_records
        END FOR
        RETURN cleaned_records
    END FUNCTION

    FUNCTION process_collections(cleaned_records)
        all_names <- [rec.name FOR rec IN cleaned_records]
        valid_email_users <- [rec.name FOR rec IN cleaned_records IF IS_VALID_EMAIL(rec.email)]
        CALL list.append(), list.sort(), list.remove()

        unique_domains <- SET(DOMAIN_OF(rec.email) FOR rec IN cleaned_records IF IS_VALID_EMAIL(rec.email))
        banned_domains <- {"spamdomain.org", "tempmail.net", "fakeinbox.com"}
        flagged <- unique_domains.intersection(banned_domains)
        trusted <- unique_domains.difference(banned_domains)

        user_age_map <- {rec.name : rec.age FOR rec IN cleaned_records IF DOMAIN_OF(rec.email) IN trusted}
        is_over_25_map <- {name : (age > 25) FOR name, age IN user_age_map.items()}

        FOR EACH name, is_over_25 IN is_over_25_map.items()
            DISPLAY name, user_age_map[name], is_over_25
        END FOR
    END FUNCTION

END DataWranglerAnalyticsTool
```
