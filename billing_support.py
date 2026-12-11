
print("========================================")
print("       BILLING SUPPORT INVESTIGATOR")
print("========================================")

# Synthetic billing records
invoices = [
    {"invoice_id": "INV-1001", "transaction_id": "TXN-5001", "customer": "Acme Health", "amount": 250.00, "status": "PAID"},
    {"invoice_id": "INV-1002", "transaction_id": "TXN-5002", "customer": "Blue Ridge Clinic", "amount": 1500.00, "status": "UNPAID"},
    {"invoice_id": "INV-1003", "transaction_id": "TXN-5001", "customer": "Acme Health", "amount": 450.00, "status": "PAID"},
    {"invoice_id": "INV-1004", "transaction_id": "TXN-5004", "customer": "Summit Medical", "amount": 800.00, "status": "OVERDUE"},
    {"invoice_id": "INV-1005", "transaction_id": "TXN-5005", "customer": "Pine Valley Clinic", "amount": 625.00, "status": "FAILED"},
]

# Track transaction IDs to detect duplicates
seen_transactions = set()

print("\nINVOICE INVESTIGATION")
print("----------------------------------------")

for invoice in invoices:

    # Check for duplicate transactions
    transaction_id = invoice["transaction_id"]

    if transaction_id in seen_transactions:
        print("\nDUPLICATE TRANSACTION DETECTED:", transaction_id)
    else:
        seen_transactions.add(transaction_id)

    # Display invoice information
    print("\nInvoice:", invoice["invoice_id"])
    print("Customer:", invoice["customer"])
    print("Amount: $", invoice["amount"])
    print("Payment status:", invoice["status"])

    # Investigate payment status
    if invoice["status"] == "PAID":
        print("Investigation: Payment received.")
    elif invoice["status"] == "UNPAID":
        print("Investigation: Payment follow-up required.")
    elif invoice["status"] == "OVERDUE":
        print("Investigation: Escalate for overdue payment.")
    elif invoice["status"] == "FAILED":
        print("Investigation: Payment failed. Investigate payment processing.")

print("\n========================================")
print("       INVESTIGATION COMPLETE")
print("========================================")
