# ==============================================================================
# DATA WRANGLER ANALYTICS TOOL
# Name: Avadhut Thakare | PRN: 2126UMLM1174
# ==============================================================================

print("========================================")
print("      DATA WRANGLER ANALYTICS TOOL      ")
print("========================================")

# ------------------------------------------------------------------------------
# 1. STRINGS AND STRING METHODS
# ------------------------------------------------------------------------------
print("\n--- 1. STRING CLEANING ---")

raw_data = """
  Rahul, Rahul@Outlook.com, 27
  PRIYA, priya@Yahoo.com, 23
  Amit, AMIT@Gmail.com, 31
  Rahul, Rahul@Outlook.com, 27
  Neha, neha@Spam.com, 29
  ROHAN, rohan@Gmail.com, 20
  Karan, karan_no_email, 34
"""

print("Raw Data:")
print(raw_data)

# Split data into lines
lines = raw_data.split("\n")
cleaned_data = []

for line in lines:
    line = line.strip()
    if line:
        parts = line.split(",")
        name = parts[0].strip().title()
        email = parts[1].strip().lower()
        age = parts[2].strip()
        cleaned_data.append((name, email, int(age)))

print("Cleaned Data:")
for user in cleaned_data:
    print(user)

# ------------------------------------------------------------------------------
# 2. LISTS AND LIST COMPREHENSIONS
# ------------------------------------------------------------------------------
print("\n--- 2. LIST PROCESSING ---")

# Create a list of user names
user_names = [user[0] for user in cleaned_data]
print("User Names:")
print(user_names)

# append() method
user_names.append("Sahil")
print("\nAfter append():")
print(user_names)

# remove() method
user_names.remove("Sahil")
print("\nAfter remove():")
print(user_names)

# sort() method
user_names.sort()
print("\nAfter sort():")
print(user_names)

# List comprehension for users with valid emails
valid_email_users = [
    user[0]
    for user in cleaned_data
    if "@" in user[1]
]
print("\nUsers with valid email addresses:")
print(valid_email_users)

# ------------------------------------------------------------------------------
# 3. TUPLES
# ------------------------------------------------------------------------------
print("\n--- 3. TUPLE CONFIGURATION ---")

CONFIG = (200, "Student", "v2.0")
print("Configuration Tuple:")
print(CONFIG)

# Tuple unpacking
max_users, default_role, version = CONFIG
print("\nTuple Unpacking:")
print("Maximum Users:", max_users)
print("Default Role:", default_role)
print("Version:", version)

# Tuple count() method
sample_tuple = ("Python", "AI", "Python", "ML")
print("\nSample Tuple:")
print(sample_tuple)
print("Number of times 'Python' appears:", sample_tuple.count("Python"))

# ------------------------------------------------------------------------------
# 4. SETS AND SET METHODS
# ------------------------------------------------------------------------------
print("\n--- 4. SET OPERATIONS ---")

# Extract unique email domains
email_domains = {
    user[1].split("@")[1]
    for user in cleaned_data
    if "@" in user[1]
}
print("Unique Email Domains:")
print(email_domains)

# Banned domains
banned_domains = {"spam.com", "fake.com"}
print("\nBanned Domains:")
print(banned_domains)

# Intersection
banned_found = email_domains.intersection(banned_domains)
print("\nBanned Domains Found:")
print(banned_found)

# Difference
safe_domains = email_domains.difference(banned_domains)
print("\nSafe Email Domains:")
print(safe_domains)

# ------------------------------------------------------------------------------
# 5. DICTIONARIES
# ------------------------------------------------------------------------------
print("\n--- 5. DICTIONARY PROCESSING ---")

# Create dictionary of names and ages
user_ages = {}
for user in cleaned_data:
    name = user[0]
    age = user[2]
    user_ages[name] = age

print("User Ages Dictionary:")
print(user_ages)

# Dictionary comprehension
age_category = {
    name: age > 25
    for name, age in user_ages.items()
}
print("\nAge Category Dictionary:")
print(age_category)

# ------------------------------------------------------------------------------
# 6. FINAL SUMMARY
# ------------------------------------------------------------------------------
print("\n========================================")
print("           FINAL USER SUMMARY           ")
print("========================================")

for name, is_over_25 in age_category.items():
    age = user_ages[name]
    if is_over_25:
        category = "Over 25"
    else:
        category = "25 or Under"

    print(
        f"Name: {name:<10} | "
        f"Age: {age:<3} | "
        f"Category: {category}"
    )

# ------------------------------------------------------------------------------
# 7. STATISTICAL REPORT
# ------------------------------------------------------------------------------
print("\n========================================")
print("           STATISTICAL REPORT           ")
print("========================================")

print("Total Records:", len(cleaned_data))
print("Unique Users:", len(set(user_names)))
print("Users With Valid Emails:", len(valid_email_users))
print("Unique Email Domains:", len(email_domains))
print("Banned Domains Found:", len(banned_found))

print("\n========================================")
print("        DATA WRANGLER COMPLETED         ")
print("========================================")
