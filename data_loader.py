import csv
import math
from pathlib import Path
# Define the location of the invoice dataset
DATA_FILE = Path(__file__).resolve().parent / "data" / "invoices.csv"
# Define required invoice fields
REQUIRED_FIELDS = [
    "invoice_id",
    "customer",
    "amount",
    "status",
    "transaction_id"
]
# Load invoice records from a CSV file
# Validate required invoice fields
def validate_required_fields(row):
    missing_fields = []

    for field in REQUIRED_FIELDS:
        value = row.get(field)

        if value is None or str(value).strip() == "":
            missing_fields.append(field)

    return missing_fields
def load_invoices(file_path=DATA_FILE):
    records = []

    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            missing_fields = validate_required_fields(row)

            if missing_fields:
                print(f"Row {row_number}: Missing required fields: {', '.join(missing_fields)}")
                continue

            try:
                row["amount"] = float(row["amount"])

            except (ValueError, TypeError):
                print(f"Row {row_number}: Invalid monetary amount.")
                continue

            if not math.isfinite(row["amount"]):
                print(f"Row {row_number}: Non-finite monetary amount.")
                continue

            records.append(row)

    return records
# Test the data loader independently
if __name__ == "__main__":
    invoices = load_invoices()

    print("CSV DATA INGESTION TEST")
    print("------------------------------")
    print("Total records loaded:", len(invoices))

    for invoice in invoices:
        print(invoice)