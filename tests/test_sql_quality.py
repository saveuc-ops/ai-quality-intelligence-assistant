# Tests SQL data quality checks against controlled test data.

import sqlite3
from pathlib import Path


# Locate the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define the SQL file path.
SQL_FILE = PROJECT_ROOT / "sql" / "quality_checks.sql"

# Create a connection to the SQLite database. (helper function)
def get_database_connection():

    connection = sqlite3.connect(":memory:")

    return connection


# Create an isolated orders table for SQL testing.
def create_test_table(connection):

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE orders (
            order_line_id TEXT,
            order_id TEXT,
            customer_id TEXT,
            order_date TEXT,
            product_id TEXT,
            quantity TEXT,
            unit_price TEXT,
            email TEXT,
            status TEXT
        )
    """)

    connection.commit()


# Insert controlled records into the temporary orders table.
def insert_test_record(connection, record):

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO orders (
            order_line_id,
            order_id,
            customer_id,
            order_date,
            product_id,
            quantity,
            unit_price,
            email,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, record)

    connection.commit()


# Read and separate individual SQL validation statements.
def load_sql_statements():

    with open(SQL_FILE, "r", encoding="utf-8") as file:

        sql_script = file.read()

    statements = []

    current_statement = ""

    for line in sql_script.splitlines():

        current_statement += line + "\n"

        if sqlite3.complete_statement(current_statement):

            statement = current_statement.strip()

            sql_only = "\n".join(
                line for line in statement.splitlines()
                if not line.strip().startswith("--")
            ).strip()

            if sql_only:
                statements.append(sql_only)

            current_statement = ""

    return statements


# Test that invalid quantity text is detected by the SQL check.
def test_invalid_quantity_text_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9001",
            "ORD9001",
            "CUST901",
            "2025-06-15",
            "PRD901",
            "abc",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        # Check 5 is the fifth SQL statement (index 4).

        invalid_quantity_query = statements[4]

        cursor = connection.cursor()

        cursor.execute(invalid_quantity_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "abc"

    finally:
        connection.close()


# Test that zero quantities are detected by the SQL check.
def test_zero_quantity_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9002",
            "ORD9002",
            "CUST902",
            "2025-06-15",
            "PRD902",
            "0",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_quantity_query = statements[4]

        cursor = connection.cursor()

        cursor.execute(invalid_quantity_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "0"

    finally:
        connection.close()


# Test that negative quantities are detected by the SQL check.
def test_negative_quantity_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9003",
            "ORD9003",
            "CUST903",
            "2025-06-15",
            "PRD903",
            "-5",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_quantity_query = statements[4]

        cursor = connection.cursor()

        cursor.execute(invalid_quantity_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "-5"

    finally:
        connection.close()


# Test that a valid positive quantity is not flagged by the SQL check.
def test_valid_quantity_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9004",
            "ORD9004",
            "CUST904",
            "2025-06-15",
            "PRD904",
            "3",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_quantity_query = statements[4]

        cursor = connection.cursor()

        cursor.execute(invalid_quantity_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()


# Test that negative unit prices are detected by the SQL check.
def test_negative_unit_price_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9005",
            "ORD9005",
            "CUST905",
            "2025-06-15",
            "PRD905",
            "2",
            "-10.00",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_price_query = statements[5]

        cursor = connection.cursor()

        cursor.execute(invalid_price_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "-10.00"

    finally:
        connection.close()


# Test that a valid positive unit price is not flagged by the SQL check.
def test_valid_unit_price_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9006",
            "ORD9006",
            "CUST906",
            "2025-06-15",
            "PRD906",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_price_query = statements[5]

        cursor = connection.cursor()

        cursor.execute(invalid_price_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()


# Test that invalid order statuses are detected by the SQL check.
def test_invalid_order_status_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9007",
            "ORD9007",
            "CUST907",
            "2025-06-15",
            "PRD907",
            "2",
            "19.99",
            "customer@example.com",
            "On Hold"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_status_query = statements[6]

        cursor = connection.cursor()

        cursor.execute(invalid_status_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "On Hold"

    finally:
        connection.close()


# Test that a valid order status is not flagged by the SQL check.
def test_valid_order_status_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9008",
            "ORD9008",
            "CUST908",
            "2025-06-15",
            "PRD908",
            "2",
            "19.99",
            "customer@example.com",
            "processing"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_status_query = statements[6]

        cursor = connection.cursor()

        cursor.execute(invalid_status_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()


# Test that invalid email addresses are detected by the SQL check.
def test_invalid_email_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9009",
            "ORD9009",
            "CUST909",
            "2025-06-15",
            "PRD909",
            "2",
            "19.99",
            "invalid-email",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_email_query = statements[7]

        cursor = connection.cursor()

        cursor.execute(invalid_email_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "invalid-email"

    finally:
        connection.close()


# Test that a valid email address is not flagged by the SQL check.
def test_valid_email_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9010",
            "ORD9010",
            "CUST910",
            "2025-06-15",
            "PRD910",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_email_query = statements[7]

        cursor = connection.cursor()

        cursor.execute(invalid_email_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()


# Test that invalid customer ID formats are detected by the SQL check.
def test_invalid_customer_id_format_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9011",
            "ORD9011",
            "CUSTABC",
            "2025-06-15",
            "PRD911",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_identifier_query = statements[8]

        cursor = connection.cursor()

        cursor.execute(invalid_identifier_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][0] == "customer_id"
        assert results[0][1] == "CUSTABC"

    finally:
        connection.close()


# Test that a valid customer ID format is not flagged by the SQL check.
def test_valid_customer_id_format_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9012",
            "ORD9012",
            "CUST912",
            "2025-06-15",
            "PRD912",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        invalid_identifier_query = statements[8]

        cursor = connection.cursor()

        cursor.execute(invalid_identifier_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()


# Test that order dates outside the approved range are detected.
def test_order_date_outside_approved_range_is_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9013",
            "ORD9013",
            "CUST913",
            "2026-01-15",
            "PRD913",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        date_range_query = statements[9]

        cursor = connection.cursor()

        cursor.execute(date_range_query)

        results = cursor.fetchall()

        assert len(results) == 1
        assert results[0][1] == "2026-01-15"

    finally:
        connection.close()


# Test that an order date within the approved range is not flagged.
def test_order_date_within_approved_range_is_not_detected():

    connection = get_database_connection()

    try:

        create_test_table(connection)

        test_record = (
            "LINE9014",
            "ORD9014",
            "CUST914",
            "2025-06-15",
            "PRD914",
            "2",
            "19.99",
            "customer@example.com",
            "pending"
        )

        insert_test_record(connection, test_record)

        statements = load_sql_statements()

        date_range_query = statements[9]

        cursor = connection.cursor()

        cursor.execute(date_range_query)

        results = cursor.fetchall()

        assert len(results) == 0

    finally:
        connection.close()