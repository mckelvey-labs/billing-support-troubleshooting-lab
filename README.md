# Billing Support Troubleshooting Lab

[![Python Automated Tests](https://github.com/mckelvey-labs/billing-support-troubleshooting-lab/actions/workflows/python-tests.yml/badge.svg?branch=main)](https://github.com/mckelvey-labs/billing-support-troubleshooting-lab/actions/workflows/python-tests.yml)

A Python-based billing investigation and automated decision-support application demonstrating practical billing operations, invoice troubleshooting, payment investigation, business rules engineering, and automated software testing.

## Project Overview

This project simulates common billing support scenarios using fictional customer and invoice records.

The application combines billing operations knowledge with software engineering principles to automate invoice classification, identify potential billing discrepancies, recommend investigation actions, and support consistent case handling.

The project is designed as a foundation for future SQL integration, workflow automation, and AI-assisted billing support.

## Project Status

| Metric | Result |
|---|---:|
| Automated test methods | 19 |
| Passing tests | 19 |
| Test success rate | 100% |
| Test failures | 0 |
| Test errors | 0 |
| Classification categories | 8 |
| Synthetic invoice records | 9 |
| External Python dependencies | 0 |

## Features

### Billing Investigation

- Displays synthetic customer invoice records.
- Searches invoices by invoice ID.
- Searches invoices by customer name.
- Filters invoices by payment status.
- Identifies paid and unpaid invoices.
- Flags overdue invoices for escalation.
- Identifies failed payment transactions.
- Dynamically detects duplicate transaction IDs.
- Validates zero-dollar and negative invoice amounts.
- Identifies unrecognized payment statuses.
- Flags invalid invoice amounts for HOLD review.
- Generates automated investigation summaries.

### Automated Decision Support

- Classifies invoices using deterministic business rules.
- Prioritizes competing billing issues.
- Generates classification-specific investigation recommendations.
- Provides a manual investigation fallback for unknown classifications.
- Supports consistent and explainable decision-making.

### Application Interface

- Interactive command-line menu.
- Invoice ID search.
- Customer search.
- Payment status filtering.
- Complete invoice listing.
- Invalid menu selection handling.
- Payment status input validation.

## Automated Classification Engine

| Classification | Investigation purpose |
|---|---|
| AMOUNT_VALIDATION | Review zero-dollar invoice amounts |
| AMOUNT_DISCREPANCY | Investigate negative amounts or adjustments |
| DUPLICATE_REVIEW | Verify potential duplicate transactions |
| PAYMENT_PROCESSING | Investigate failed payment processing |
| PAYMENT_ESCALATION | Escalate overdue invoices |
| PAYMENT_FOLLOW_UP | Follow up on unpaid invoices |
| NO_ACTION_REQUIRED | Identify valid paid invoices |
| STATUS_VALIDATION | Investigate unrecognized payment statuses |

The classification engine applies a defined priority hierarchy to determine the primary investigation category when multiple billing conditions exist.

## Application Architecture

```text
Synthetic Invoice Dataset
          |
          v
Dynamic Duplicate Detection
          |
          v
Business Rules Classification
          |
          v
Automated Action Recommendation
          |
          v
Investigation Summary
          |
          v
Interactive User Interface
```

## Software Engineering Practices

This project demonstrates:

- Modular Python application development.
- Separation of concerns.
- Dependency injection.
- Software refactoring.
- Dictionary-based transaction counting.
- Set-based duplicate detection.
- Deterministic business rules.
- Defensive programming.
- Exception-preventive input validation.
- Automated regression testing.
- Test-driven development.
- Git version control.
- Repository hygiene using `.gitignore`.

The duplicate-detection algorithm uses dictionary-based counting and sets to identify repeated transaction IDs with expected linear time complexity.

## Automated Testing

The application includes an automated testing suite built with Python's standard `unittest` framework.

### Testing Coverage

- All eight classification outcomes.
- Standard duplicate detection.
- Datasets without duplicate transactions.
- Empty datasets.
- Transactions appearing multiple times.
- Classification-specific action recommendations.
- Unknown classification fallback.
- Zero-dollar amount precedence.
- Negative amount precedence.
- Duplicate transaction precedence.
- Unknown payment status handling.
- Multi-component workflow integration.
- Automated investigation summary verification.

### Testing Techniques

- Unit testing.
- Integration testing.
- Regression testing.
- Boundary testing.
- Negative testing.
- Parameterized testing using `subTest()`.
- Standard output capture.
- Test-driven development (TDD).

### Test-Driven Defect Resolution

During development, an issue was identified in which unrecognized payment statuses could incorrectly receive a classification of `NO_ACTION_REQUIRED`.

The defect was addressed through the following process:

1. Created an automated test to reproduce the defect.
2. Confirmed the expected test failure.
3. Updated the classification engine.
4. Introduced a dedicated `STATUS_VALIDATION` classification.
5. Implemented a corresponding investigation recommendation.
6. Updated investigation summary reporting.
7. Verified the correction through automated regression and integration testing.

This demonstrates a practical application of the Red-Green-Refactor testing methodology.

## Example Investigation Summary

```text
Total invoices reviewed: 9
Invoices placed on HOLD: 2
Unique duplicate transaction IDs: 2
Invoices requiring duplicate review: 4
Payment processing cases: 1
Payment follow-ups required: 0
Payment escalations required: 1
Invoices requiring no action: 0
Status validation cases: 1
```

## Technologies

- Python 3
- Python unittest
- Python standard library
- Visual Studio Code
- Git
- GitHub

No third-party Python packages are required.

## Repository Structure

```text
billing-support-troubleshooting-lab/
    billing_support.py
    test_billing_support.py
    README.md
    .gitignore
```

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the application:

```bash
python billing_support.py
```

5. Follow the interactive menu.

## How to Run Automated Tests

From the project directory, execute:

```bash
python -m unittest test_billing_support -v
```

Expected test summary:

```text
Ran 19 tests

OK
```

## Development Roadmap

- [x] Initial invoice investigation
- [x] Failed payment detection
- [x] Duplicate transaction detection
- [x] Invoice amount validation
- [x] Invoice and customer searches
- [x] Payment status filtering
- [x] Menu-driven application
- [x] Automated support case classification
- [x] Escalation and investigation recommendations
- [x] Dynamic duplicate detection
- [x] Algorithm optimization
- [x] Modular application architecture
- [x] Dependency injection
- [x] Automated unit testing
- [x] Boundary and negative testing
- [x] Classification precedence testing
- [x] Test-driven defect resolution
- [x] Automated integration testing
- [x] Investigation summary verification
- [ ] CSV data import and export
- [ ] SQL database integration
- [ ] Structured application logging
- [ ] REST API integration
- [ ] Continuous integration with GitHub Actions
- [ ] AI-assisted billing support
- [ ] Large language model integration
- [ ] AI response evaluation
- [ ] Human-in-the-loop review workflows

## Current Limitations

- The application currently uses synthetic, in-memory invoice records.
- Classification is rule-based rather than machine learning or LLM-powered.
- Each invoice receives one primary classification.
- Potential duplicate transactions require human verification.
- Automated tests do not yet cover every malformed data scenario or interactive menu behavior.
- Formal code coverage measurement has not yet been implemented.
- Investigation recommendations do not execute actual payment actions.

## Data and Privacy

All demonstration records are fictional. No real customer, patient, employer, or confidential billing information is used.

This application is an educational software engineering project and is not intended to make autonomous financial or healthcare billing decisions in production environments.

## About

Developed by **McKelvey Labs** as part of a hands-on AI engineering and software development training program.

The project combines billing operations domain knowledge with Python development, automated decision support, software quality assurance, business process automation, and the foundations of AI engineering.