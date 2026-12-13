import unittest
import tempfile
import io

from pathlib import Path
from contextlib import redirect_stdout
from data_loader import load_invoices


# Automated tests for CSV data ingestion
class TestDataLoader(unittest.TestCase):

    # Create an isolated temporary directory
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.csv_path = Path(self.temp_dir.name) / "test_invoices.csv"

    # Create a temporary CSV dataset
    def write_csv(self, rows):
        header = "invoice_id,customer,amount,status,transaction_id\n"

        content = header + "\n".join(rows)

        self.csv_path.write_text(content, encoding="utf-8")

    # Test loading a valid invoice
    def test_valid_invoice(self):
        self.write_csv([
            "TEST-001,Test Medical,250.00,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["invoice_id"], "TEST-001")
        self.assertEqual(records[0]["customer"], "Test Medical")
        self.assertEqual(records[0]["amount"], 250.00)
        self.assertEqual(records[0]["status"], "PAID")
        self.assertEqual(records[0]["transaction_id"], "TXN-001")

    # Test monetary data type conversion
    def test_amount_conversion(self):
        self.write_csv([
            "TEST-002,Test Hospital,1500.50,UNPAID,TXN-002"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 1)
        self.assertIsInstance(records[0]["amount"], float)
        self.assertEqual(records[0]["amount"], 1500.50)

    # Test missing invoice ID
    def test_missing_invoice_id(self):
        self.write_csv([
            ",Test Medical,250.00,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test missing customer
    def test_missing_customer(self):
        self.write_csv([
            "TEST-001,,250.00,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test missing amount
    def test_missing_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test missing payment status
    def test_missing_status(self):
        self.write_csv([
            "TEST-001,Test Medical,250.00,,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test missing transaction ID
    def test_missing_transaction_id(self):
        self.write_csv([
            "TEST-001,Test Medical,250.00,PAID,"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test whitespace-only customer field
    def test_whitespace_only_field(self):
        self.write_csv([
            "TEST-001,   ,250.00,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test alphabetical monetary amount
    def test_alphabetical_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,ABC,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test currency-formatted monetary amount
    def test_currency_formatted_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,$500,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test NaN monetary amount
    def test_nan_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,NaN,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test infinite monetary amount
    def test_infinite_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,Infinity,PAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 0)

    # Test zero-dollar invoice amount
    def test_zero_amount(self):
        self.write_csv([
            "TEST-001,Test Medical,0.00,UNPAID,TXN-001"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["amount"], 0.00)

    # Test negative invoice amount
    def test_negative_amount(self):
        self.write_csv([
            "TEST-002,Test Hospital,-150.00,UNPAID,TXN-002"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["amount"], -150.00)

    # Test empty dataset
    def test_empty_dataset(self):
        self.write_csv([])

        records = load_invoices(self.csv_path)

        self.assertEqual(records, [])

    # Test mixed valid and invalid invoice records
    def test_mixed_dataset(self):
        self.write_csv([
            "TEST-001,Test Medical,250.00,PAID,TXN-001",
            "TEST-002,Test Hospital,ABC,UNPAID,TXN-002",
            "TEST-003,Test Clinic,450.00,PAID,TXN-003",
            "TEST-004,,500.00,PAID,TXN-004",
            "TEST-005,Test Healthcare,NaN,PAID,TXN-005"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["invoice_id"], "TEST-001")
        self.assertEqual(records[1]["invoice_id"], "TEST-003")

    # Test loading multiple valid invoices
    def test_multiple_valid_records(self):
        self.write_csv([
            "TEST-001,Test Medical,250.00,PAID,TXN-001",
            "TEST-002,Test Hospital,500.00,UNPAID,TXN-002",
            "TEST-003,Test Clinic,750.00,OVERDUE,TXN-003"
        ])

        records = load_invoices(self.csv_path)

        self.assertEqual(len(records), 3)

        total_amount = sum(record["amount"] for record in records)

        self.assertEqual(total_amount, 1500.00)

    # Test validation warning messages
    def test_validation_warnings(self):
        self.write_csv([
            "TEST-001,,250.00,PAID,TXN-001",
            "TEST-002,Test Hospital,ABC,PAID,TXN-002",
            "TEST-003,Test Clinic,Infinity,PAID,TXN-003"
        ])

        output = io.StringIO()

        with redirect_stdout(output):
            records = load_invoices(self.csv_path)

        warnings = output.getvalue()

        self.assertEqual(len(records), 0)

        self.assertIn(
            "Row 2: Missing required fields: customer",
            warnings
        )

        self.assertIn(
            "Row 3: Invalid monetary amount.",
            warnings
        )

        self.assertIn(
            "Row 4: Non-finite monetary amount.",
            warnings
        )