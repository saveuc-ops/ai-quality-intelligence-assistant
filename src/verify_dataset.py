import csv
# lets us read the two dataset files
from collections import Counter
# helps us count repeated values, which will be esp. useful for identifying duplicate order_line_id values

# Load the clean dataset
with open("data/northstar_retail_orders_clean.csv", newline="", encoding="utf-8") as file:
    clean_records = list(csv.DictReader(file))

# Load the defective dataset
with open("data/northstar_retail_orders.csv", newline="", encoding="utf-8") as file:
    defective_records = list(csv.DictReader(file))

# Verify dataset record counts
print("CLEAN DATASET")
print("Total records:",len(clean_records))

print("\nDEFECTIVE DATASET")
print("Total records:",len(defective_records))


# Verify intentional data-quality defects
# 1. Missing required values
missing_count = sum(
    1 for record in defective_records
    if record["customer_id"] == ""
)

# 2. Duplicate order_line_id values
id_counts = Counter(
    record["order_line_id"] for record in defective_records
)

duplicate_count = sum(
    count for count in id_counts.values() if count > 1
)

duplicate_groups = sum(
    1 for count in id_counts.values() if count > 1
)

# 3. Invalid identifier formats
invalid_identifier_count = sum(
    1 for record in defective_records
    if record["customer_id"] == "CUSTABC"
)

# 4. Invalid dates
invalid_date_count = sum(
    1 for record in defective_records
    if record["order_date"] == "2025-13-45"
)

# 5. Dates outside the approved range
outside_date_count = sum(
    1 for record in defective_records
    if record["order_date"] == "2026-01-15"
)

# 6. Invalid numeric values
invalid_numeric_count = sum(
    1 for record in defective_records
    if record["quantity"] == "0"
    or record["unit_price"] == "-10.0"
)

# 7. Invalid categorical values
invalid_category_count = sum(
    1 for record in defective_records
    if record["status"] == "On Hold"
)

# 8. Invalid email addresses
invalid_email_count = sum(
    1 for record in defective_records
    if record["email"] == "invalid-email"
)

print("\nDEFECT DISTRIBUTION")
print("Missing required values:", missing_count)
print("Duplicate identifier records:", duplicate_count)
print("Duplicate identifier groups", duplicate_groups)
print("Invalid identifier formats:", invalid_identifier_count)
print("Invalid dates:", invalid_date_count)
print("Dates outside range:", outside_date_count)
print("Invalid numeric values:", invalid_numeric_count)
print("Invalid categorical values:", invalid_category_count)
print("Invalid email addresses:", invalid_email_count)