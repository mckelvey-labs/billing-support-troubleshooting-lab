


# Synthetic billing records
invoices = [
    {"invoice_id": "INV-1001", "transaction_id": "TXN-5001", "customer": "Acme Health", "amount": 250.00, "status": "PAID"},
    {"invoice_id": "INV-1002", "transaction_id": "TXN-5002", "customer": "Blue Ridge Clinic", "amount": 1500.00, "status": "UNPAID"},
    {"invoice_id": "INV-1003", "transaction_id": "TXN-5001", "customer": "Acme Health", "amount": 450.00, "status": "PAID"},
    {"invoice_id": "INV-1004", "transaction_id": "TXN-5004", "customer": "Summit Medical", "amount": 800.00, "status": "OVERDUE"},
    {"invoice_id": "INV-1005", "transaction_id": "TXN-5005", "customer": "Pine Valley Clinic", "amount": 625.00, "status": "FAILED"},
    {"invoice_id": "INV-1006", "transaction_id": "TXN-5006", "customer": "Oak Valley Medical", "amount": 0.00, "status": "UNPAID"},
    {"invoice_id": "INV-1007", "transaction_id": "TXN-5007", "customer": "Riverbend Clinic", "amount": -150.00, "status": "UNPAID"},
        {
        "invoice_id": "INV-1008",
        "customer": "Blue Ridge Clinic",
        "amount": 350.0,
        "status": "PAID",
        "transaction_id": "TXN-5002"
    },
    {
        "invoice_id": "INV-1009",
        "transaction_id": "TXN-5009",
        "customer": "Cedar Valley Medical",
        "amount": 575.00,
        "status": "UNKNOWN"
    }
]


# Display one invoice
def display_invoice(invoice):
    print("\nInvoice ID:", invoice["invoice_id"])
    print("Customer:", invoice["customer"])
    print("Amount: $", invoice["amount"])
    print("Payment Status:", invoice["status"])
# Identify duplicate transaction IDs
def find_duplicate_transactions(invoice_records):
    transaction_counts = {}

    for invoice in invoice_records:
        transaction_id = invoice["transaction_id"]

        transaction_counts[transaction_id] = (
            transaction_counts.get(transaction_id, 0) + 1
        )

    duplicates = set()

    for transaction_id, count in transaction_counts.items():
        if count > 1:
            duplicates.add(transaction_id)

    return duplicates
# Automatically classify billing issues
def classify_invoice(invoice, duplicate_transactions):
    if invoice["amount"] == 0:
        return "AMOUNT_VALIDATION"

    elif invoice["amount"] < 0:
        return "AMOUNT_DISCREPANCY"

    elif invoice["transaction_id"] in duplicate_transactions:
        return "DUPLICATE_REVIEW"

    elif invoice["status"] == "FAILED":
        return "PAYMENT_PROCESSING"

    elif invoice["status"] == "OVERDUE":
        return "PAYMENT_ESCALATION"

    elif invoice["status"] == "UNPAID":
        return "PAYMENT_FOLLOW_UP"
    elif invoice["status"] == "PAID":
        return "NO_ACTION_REQUIRED"
    else:
        return "STATUS_VALIDATION"


# Recommend next action based on classification
def recommend_action(classification):
    actions = {
        "AMOUNT_VALIDATION": "Review zero-dollar invoice amount.",
        "AMOUNT_DISCREPANCY": "Investigate negative amount or adjustment.",
        "DUPLICATE_REVIEW": "Verify transaction records before proceeding.",
        "PAYMENT_PROCESSING": "Investigate failed payment processing.",
        "PAYMENT_ESCALATION": "Escalate overdue invoice for follow-up.",
        "PAYMENT_FOLLOW_UP": "Contact billing department regarding payment.",
        "NO_ACTION_REQUIRED": "No further action required.",
        "STATUS_VALIDATION": "Verify payment status and investigate unrecognized values."
    }

    return actions.get(classification, "Manual investigation required.")

# Run the original investigation
def run_investigation():
    duplicate_transactions = find_duplicate_transactions(invoices)

    total_invoices = 0
    hold_count = 0
    duplicate_count = 0
    failed_count = 0
    follow_up_count = 0
    escalation_count = 0
    no_action_count = 0
    status_validation_cases = 0

    print("\nINVOICE INVESTIGATION")
    print("----------------------------------------")

    for invoice in invoices:
        total_invoices += 1

        classification = classify_invoice(
            invoice, duplicate_transactions
        )

        action = recommend_action(classification)

        display_invoice(invoice)

        print("Classification:", classification)
        print("Recommended Action:", action)

        if classification in ("AMOUNT_VALIDATION", "AMOUNT_DISCREPANCY"):
            hold_count += 1

        elif classification == "DUPLICATE_REVIEW":
            duplicate_count += 1

        elif classification == "PAYMENT_PROCESSING":
            failed_count += 1

        elif classification == "PAYMENT_FOLLOW_UP":
            follow_up_count += 1

        elif classification == "PAYMENT_ESCALATION":
            escalation_count += 1

        elif classification == "NO_ACTION_REQUIRED":
            no_action_count += 1

        elif classification == "STATUS_VALIDATION":
            status_validation_cases += 1

    print("\n========================================")
    print("       INVESTIGATION SUMMARY")
    print("========================================")

    print("Total invoices reviewed:", total_invoices)
    print("Invoices placed on HOLD:", hold_count)
    print("Unique duplicate transaction IDs:", len(duplicate_transactions))
    print("Invoices requiring duplicate review:", duplicate_count)
    print("Payment processing cases:", failed_count)
    print("Payment follow-ups required:", follow_up_count)
    print("Payment escalations required:", escalation_count)
    print("Invoices requiring no action:", no_action_count)
    print("Status validation cases:", status_validation_cases)

    print("\n========================================")
    print("       INVESTIGATION COMPLETE")
    print("========================================")

# Search by invoice ID
def search_invoice():
    search_id = input("\nEnter invoice ID to search: ").strip().upper()

    found = False

    for invoice in invoices:
        if invoice["invoice_id"] == search_id:
            found = True
            print("\nINVOICE FOUND")
            display_invoice(invoice)

    if not found:
        print("\nNo matching invoice found.")


# Search by customer name
def search_customer():
    search_name = input("\nEnter customer name to search: ").strip().lower()

    customer_found = False

    for invoice in invoices:
        if invoice["customer"].lower() == search_name:
            customer_found = True
            print("\nCUSTOMER INVOICE FOUND")
            display_invoice(invoice)

    if not customer_found:
        print("\nNo invoices found for that customer.")


# Filter by payment status
def filter_by_status():
    search_status = input(
        "\nEnter payment status (PAID, UNPAID, OVERDUE, FAILED): "
    ).strip().upper()

    valid_statuses = ["PAID", "UNPAID", "OVERDUE", "FAILED"]

    if search_status not in valid_statuses:
        print("\nInvalid payment status.")
        return

    status_found = False

    for invoice in invoices:
        if invoice["status"] == search_status:
            status_found = True
            print("\nMATCHING INVOICE")
            display_invoice(invoice)

    if not status_found:
        print("\nNo invoices found with that payment status.")


# View all invoices
def view_all_invoices():
    print("\n========================================")
    print("             ALL INVOICES")
    print("========================================")

    for invoice in invoices:
        display_invoice(invoice)


# Main application menu
def show_menu():
    while True:
        print("\n========================================")
        print("     BILLING SUPPORT INVESTIGATION")
        print("========================================")
        print("1. Search by Invoice ID")
        print("2. Search by Customer")
        print("3. Filter by Payment Status")
        print("4. View All Invoices")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            search_invoice()
        elif choice == "2":
            search_customer()
        elif choice == "3":
            filter_by_status()
        elif choice == "4":
            view_all_invoices()
        elif choice == "5":
            print("\nThank you for using Billing Support Investigator.")
            print("Application closed.")
            break
        else:
            print("\nInvalid selection. Please choose 1 through 5.")





# Start the application
if __name__ == "__main__":
    print("========================================")
    print("       BILLING SUPPORT INVESTIGATOR")
    print("========================================")

    run_investigation()
    show_menu()
