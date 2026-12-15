# Generate synthetic data

import random
import csv
from datetime import date, timedelta

# Dataset configuration
RANDOM_SEED = 42
TOTAL_RECORDS = 500

START_DATE = date(2025, 1, 1)
END_DATE = date(2025, 12, 31)

# Approved order statuses
ORDER_STATUSES = [
    "Pending",
    "Processing",
    "Shipped",
    "Delivered",
    "Cancelled",
    "Returned"
]


# Identifier generation
def generate_order_line_id(number):
    return f"LINE{number:04d}"

def generate_order_id(number):
    return f"ORD{number:04d}"

def generate_customer_id(number):
    return f"CUST{number:03d}"

def generate_product_id(number):
    return f"PRD{number:03d}"


# Generate one valid order-line record
    # Random Date
def generate_random_date():
    days_between = (END_DATE - START_DATE).days

    random_days = random.randint(0, days_between)

    return START_DATE + timedelta(days=random_days)

    # One Valid Record
def generate_valid_record(line_number):

    customer_number = random.randint(501, 600)
    order_number = random.randint(1001, 1350)
    product_number = random.randint(101, 130)

    customer_id = generate_customer_id(customer_number)

    record = {
        "order_line_id": generate_order_line_id(line_number),
        "order_id": generate_order_id(order_number),
        "customer_id": customer_id,
        "order_date": generate_random_date().isoformat(),
        "product_id": generate_product_id(product_number),
        "quantity": random.randint(1, 10),
        "unit_price": round(random.uniform(5.00, 250.00), 2),
        "email": f"customer{customer_number}@example.com",
        "status": random.choice(ORDER_STATUSES)
    }

    return record


# Generate the 500-record dataset
def generate_dataset():

    # Initialize random seed for reproducibility
    random.seed(RANDOM_SEED)

    records = []

    for line_number in range(1, TOTAL_RECORDS + 1):
        record = generate_valid_record(line_number)
        records.append(record)

    return records

# Introduce Planned Defects
def introduce_defects(records):

    # Create a separate copy so the clean records remain unchanged
    defective_records = [record.copy() for record in records]

    # Select 50 different records to receive intentional defects
    defect_indices = random.sample(range(len(defective_records)), 50)

    # Assign selected records to each defect category
    missing_indices = defect_indices[0:10]
    duplicate_indices = defect_indices[10:16]
    invalid_identifier_indices = defect_indices[16:24]
    invalid_date_indices = defect_indices[24:27]
    outside_date_indices = defect_indices[27:30]
    invalid_numeric_indices = defect_indices[30:38]
    invalid_category_indices = defect_indices[38:44]
    invalid_email_indices = defect_indices[44:50]

    # Introduce missing required values
    for index in missing_indices:
        defective_records[index]["customer_id"] = ""
    
    # Introduce duplicate order_line_id values
    for i in range(0, len(duplicate_indices), 2):
        first_index = duplicate_indices[i]
        second_index = duplicate_indices[i + 1]

        defective_records[second_index]["order_line_id"] = (
            defective_records[first_index]["order_line_id"]
        )

    # Introduce invalid identifier formats
    for index in invalid_identifier_indices:
        defective_records[index]["customer_id"] = "CUSTABC"

    # Introduce invalid dates
    for index in invalid_date_indices:
        defective_records[index]["order_date"] = "2025-13-45"

    # Introduce dates outside the approved 2025 range
    for index in outside_date_indices:
        defective_records[index]["order_date"] = "2026-01-15"

    # Introduce invalid numeric values
    for index in invalid_numeric_indices[:4]:
        defective_records[index]["quantity"] = 0
    for index in invalid_numeric_indices[4:]:
        defective_records[index]["unit_price"] = -10.00

    # Introduce invalid categorical values
    for index in invalid_category_indices:
        defective_records[index]["status"] = "On Hold"

    # Introduce invalid email addresses
    for index in invalid_email_indices:
        defective_records[index]["email"] = "invalid-email"

    return defective_records


# Save dataset
def save_dataset(records):

    output_file = "data/northstar_retail_orders_clean.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"\nDataset saved to: {output_file}")



# Generate and save both datasets

if __name__ == "__main__":

    # Generate the clean dataset
    dataset = generate_dataset()

    save_dataset(dataset)

    print(f"Total clean records generated: {len(dataset)}")

    # Create a separate dataset with intentional defects
    defective_dataset = introduce_defects(dataset)

    # Save the defective dataset
    output_file = "data/northstar_retail_orders.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=defective_dataset[0].keys()
        )

        writer.writeheader()
        writer.writerows(defective_dataset)

    print(f"\nDefective dataset saved to: {output_file}")
    print(f"Total defective records: {len(defective_dataset)}")

    print("\nFirst defective record:")
    print(defective_dataset[0])