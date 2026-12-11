
# Billing Support Troubleshooting Lab

A Python-based billing investigation application demonstrating practical billing support, invoice troubleshooting, and payment investigation workflows.

## Project Overview

This project simulates common billing support scenarios using fictional customer and invoice records.

The goal is to demonstrate how Python can help organize billing investigations, identify payment issues, validate invoice data, and support consistent case handling.

## Features

- Displays synthetic customer invoice records.
- Searches invoices by invoice ID.
- Searches invoices by customer name.
- Filters invoices by payment status.
- Identifies paid invoices.
- Identifies unpaid invoices requiring follow-up.
- Flags overdue invoices for escalation.
- Identifies failed payment transactions.
- Detects duplicate transaction IDs.
- Validates invoice amounts.
- Flags zero-dollar and negative invoice amounts for investigation.
- Places invoices with invalid amounts on HOLD.
- Generates an automated investigation summary.
- Tracks total invoices reviewed, holds, duplicate transactions, failed payments, and payment follow-ups.
- Provides an interactive menu for navigating application functions.
- Handles invalid menu selections and payment status entries.

## Technologies

- Python 3
- Visual Studio Code
- Git
- GitHub

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the application:

```bash
python billing_support.py
```

5. Follow the interactive menu.

## Development Roadmap

- [x] Initial invoice investigation
- [x] Failed payment detection
- [x] Duplicate transaction detection
- [x] Invoice amount validation
- [x] Invoice and customer searches
- [x] Payment status filtering
- [x] Menu-driven application
- [ ] Automated support case classification
- [ ] Escalation recommendations
- [ ] SQL integration
- [ ] AI-assisted billing support

## Data and Privacy

All demonstration records are fictional. No real customer, patient, employer, or confidential billing information is used.

## About

Developed by McKelvey Labs as part of a hands-on journey into Python development, business automation, and AI engineering.
