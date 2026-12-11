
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
    {"invoice_id": "INV-1006", "transaction_id": "TXN-5006", "customer": "Oak Valley Medical", "amount": 0.00, "status": "UNPAID"},
    {"invoice_id": "INV-1007", "transaction_id": "TXN-5007", "customer": "Riverbend Clinic", "amount": -150.00, "status": "UNPAID"},
]

# Track transaction IDs to detect duplicates
seen_transactions = set()
# Investigation summary counters
total_invoices = 0
hold_count = 0
duplicate_count = 0
failed_count = 0
follow_up_count = 0
print("\nINVOICE INVESTIGATION")
print("----------------------------------------")

for invoice in invoices:
    total_invoices += 1
    # Check for duplicate transactions
    transaction_id = invoice["transaction_id"]

    if transaction_id in seen_transactions:
        print("\nDUPLICATE TRANSACTION DETECTED:", transaction_id)
        duplicate_count += 1
    else:
        seen_transactions.add(transaction_id)

    # Display invoice information
    print("\nInvoice:", invoice["invoice_id"])
    print("Customer:", invoice["customer"])
    print("Amount: $", invoice["amount"])
    print("Payment status:", invoice["status"])
    # Validate invoice amount
    if invoice["amount"] == 0:
        print("WARNING: Zero-dollar invoice. Investigate amount.")
    elif invoice["amount"] < 0:
        print("INVALID: Negative invoice amount. Investigate adjustment.")
    # Investigate payment status
    if invoice["amount"] <= 0:
        print("Investigation: HOLD - Resolve invoice amount discrepancy first.")
        hold_count += 1
    elif invoice["status"] == "PAID":
        print("Investigation: Payment received.")
    elif invoice["status"] == "UNPAID":
        print("Investigation: Payment follow-up required.")
        follow_up_count += 1
    elif invoice["status"] == "OVERDUE":
        print("Investigation: Escalate for overdue payment.")
    elif invoice["status"] == "FAILED":
        print("Investigation: Payment failed. Investigate payment processing.")
        failed_count += 1
print("\n========================================")
print("       INVESTIGATION SUMMARY")
print("========================================")

print("Total invoices reviewed:", total_invoices)
print("Invoices placed on HOLD:", hold_count)
print("Duplicate transactions:", duplicate_count)
print("Failed payments:", failed_count)
print("Payment follow-ups required:", follow_up_count)
print("\n========================================")
print("       INVESTIGATION COMPLETE")
print("========================================")
