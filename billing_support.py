
print("========================================")
print("       BILLING SUPPORT INVESTIGATOR")
print("========================================")

# Synthetic billing records
invoices = [
    {"invoice_id": "INV-1001", "customer": "Acme Health", "amount": 250.00, "status": "PAID"},
    {"invoice_id": "INV-1002", "customer": "Blue Ridge Clinic", "amount": 1500.00, "status": "UNPAID"},
    {"invoice_id": "INV-1003", "customer": "Acme Health", "amount": 450.00, "status": "PAID"},
    {"invoice_id": "INV-1004", "customer": "Summit Medical", "amount": 800.00, "status": "OVERDUE"},
]

print("\nINVOICE INVESTIGATION")
print("----------------------------------------")

for invoice in invoices:
    print("\nInvoice:", invoice["invoice_id"])
    print("Customer:", invoice["customer"])
    print("Amount: $", invoice["amount"])
    print("Payment status:", invoice["status"])

    if invoice["status"] == "PAID":
        print("Investigation: Payment received.")
    elif invoice["status"] == "UNPAID":
        print("Investigation: Payment follow-up required.")
    elif invoice["status"] == "OVERDUE":
        print("Investigation: Escalate for overdue payment.")

print("\n========================================")
print("       INVESTIGATION COMPLETE")
print("========================================")

