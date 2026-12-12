import unittest
import io

from contextlib import redirect_stdout

from billing_support import (
    classify_invoice,
    find_duplicate_transactions,
    recommend_action,
    run_investigation
)


class TestBillingSupport(unittest.TestCase):

    def test_zero_amount(self):
        invoice = {
            "invoice_id": "TEST-001",
            "transaction_id": "TXN-TEST-001",
            "customer": "Test Medical",
            "amount": 0.00,
            "status": "UNPAID"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "AMOUNT_VALIDATION")

    def test_negative_amount(self):
        invoice = {
            "invoice_id": "TEST-002",
            "transaction_id": "TXN-TEST-002",
            "customer": "Test Medical",
            "amount": -150.00,
            "status": "UNPAID"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "AMOUNT_DISCREPANCY")
    
    def test_duplicate_transaction(self):
        invoice = {
            "invoice_id": "TEST-003",
            "transaction_id": "TXN-TEST-003",
            "customer": "Test Medical",
            "amount": 450.00,
            "status": "PAID"
        }

        duplicate_transactions = {"TXN-TEST-003"}

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "DUPLICATE_REVIEW")
    def test_failed_payment(self):
        invoice = {
            "invoice_id": "TEST-004",
            "transaction_id": "TXN-TEST-004",
            "customer": "Test Medical",
            "amount": 625.00,
            "status": "FAILED"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "PAYMENT_PROCESSING")
    def test_overdue_payment(self):
        invoice = {
            "invoice_id": "TEST-005",
            "transaction_id": "TXN-TEST-005",
            "customer": "Test Medical",
            "amount": 800.00,
            "status": "OVERDUE"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "PAYMENT_ESCALATION")
    def test_unpaid_invoice(self):
        invoice = {
            "invoice_id": "TEST-006",
            "transaction_id": "TXN-TEST-006",
            "customer": "Test Medical",
            "amount": 1500.00,
            "status": "UNPAID"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "PAYMENT_FOLLOW_UP")
    def test_paid_invoice(self):
        invoice = {
            "invoice_id": "TEST-007",
            "transaction_id": "TXN-TEST-007",
            "customer": "Test Medical",
            "amount": 250.00,
            "status": "PAID"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "NO_ACTION_REQUIRED")
    def test_find_duplicate_transactions(self):
        invoice_records = [
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-002"},
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-003"},
            {"transaction_id": "TXN-002"}
        ]

        result = find_duplicate_transactions(invoice_records)

        self.assertEqual(result, {"TXN-001", "TXN-002"})
    def test_no_duplicate_transactions(self):
        invoice_records = [
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-002"},
            {"transaction_id": "TXN-003"}
        ]

        result = find_duplicate_transactions(invoice_records)

        self.assertEqual(result, set())
    def test_empty_dataset(self):
        invoice_records = []

        result = find_duplicate_transactions(invoice_records)

        self.assertEqual(result, set())
    def test_multiple_duplicate_occurrences(self):
        invoice_records = [
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-001"},
            {"transaction_id": "TXN-002"}
        ]

        result = find_duplicate_transactions(invoice_records)

        self.assertEqual(result, {"TXN-001"})
    def test_recommend_actions(self):
        test_cases = {
            "AMOUNT_VALIDATION": "Review zero-dollar invoice amount.",
            "AMOUNT_DISCREPANCY": "Investigate negative amount or adjustment.",
            "DUPLICATE_REVIEW": "Verify transaction records before proceeding.",
            "PAYMENT_PROCESSING": "Investigate failed payment processing.",
            "PAYMENT_ESCALATION": "Escalate overdue invoice for follow-up.",
            "PAYMENT_FOLLOW_UP": "Contact billing department regarding payment.",
            "NO_ACTION_REQUIRED": "No further action required.",
            "STATUS_VALIDATION": "Verify payment status and investigate unrecognized values."
        }

        for classification, expected_action in test_cases.items():
            with self.subTest(classification=classification):
                result = recommend_action(classification)

                self.assertEqual(result, expected_action)
    def test_unknown_classification(self):
        result = recommend_action("UNKNOWN_CLASSIFICATION")

        self.assertEqual(result, "Manual investigation required.")
    def test_amount_validation_precedence(self):
        invoice = {
            "invoice_id": "TEST-008",
            "transaction_id": "TXN-TEST-008",
            "customer": "Test Medical",
            "amount": 0.00,
            "status": "FAILED"
        }

        duplicate_transactions = {"TXN-TEST-008"}

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "AMOUNT_VALIDATION")
    def test_negative_amount_precedence(self):
        invoice = {
            "invoice_id": "TEST-009",
            "transaction_id": "TXN-TEST-009",
            "customer": "Test Medical",
            "amount": -150.00,
            "status": "OVERDUE"
        }

        duplicate_transactions = {"TXN-TEST-009"}

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "AMOUNT_DISCREPANCY")
    def test_duplicate_transaction_precedence(self):
        invoice = {
            "invoice_id": "TEST-010",
            "transaction_id": "TXN-TEST-010",
            "customer": "Test Medical",
            "amount": 625.00,
            "status": "FAILED"
        }

        duplicate_transactions = {"TXN-TEST-010"}

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "DUPLICATE_REVIEW")
    def test_unknown_payment_status(self):
        invoice = {
            "invoice_id": "TEST-011",
            "transaction_id": "TXN-TEST-011",
            "customer": "Test Medical",
            "amount": 500.00,
            "status": "UNKNOWN"
        }

        duplicate_transactions = set()

        result = classify_invoice(invoice, duplicate_transactions)

        self.assertEqual(result, "STATUS_VALIDATION")
    def test_billing_workflow_integration(self):
        invoice_records = [
            {
                "invoice_id": "INT-001",
                "transaction_id": "TXN-INT-001",
                "customer": "Integration Medical",
                "amount": 500.00,
                "status": "PAID"
            },
            {
                "invoice_id": "INT-002",
                "transaction_id": "TXN-INT-001",
                "customer": "Integration Medical",
                "amount": 500.00,
                "status": "PAID"
            }
        ]

        duplicate_transactions = find_duplicate_transactions(
            invoice_records
        )

        for invoice in invoice_records:
            classification = classify_invoice(
                invoice, duplicate_transactions
            )

            action = recommend_action(classification)

            self.assertEqual(classification, "DUPLICATE_REVIEW")

            self.assertEqual(
                action,
                "Verify transaction records before proceeding."
            )
    def test_investigation_summary(self):
        captured_output = io.StringIO()

        with redirect_stdout(captured_output):
            run_investigation()

        output = captured_output.getvalue()

        self.assertIn("Total invoices reviewed: 9", output)
        self.assertIn("Invoices placed on HOLD: 2", output)
        self.assertIn("Unique duplicate transaction IDs: 2", output)
        self.assertIn("Invoices requiring duplicate review: 4", output)
        self.assertIn("Payment processing cases: 1", output)
        self.assertIn("Payment follow-ups required: 0", output)
        self.assertIn("Payment escalations required: 1", output)
        self.assertIn("Invoices requiring no action: 0", output)
        self.assertIn("Status validation cases: 1", output)
    def test_intentional_ci_failure(self):
        self.assertEqual(1, 2)
if __name__ == "__main__":
    unittest.main()