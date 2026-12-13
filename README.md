# Billing Support Troubleshooting Lab

[![Python Automated Tests](https://github.com/mckelvey-labs/billing-support-troubleshooting-lab/actions/workflows/python-tests.yml/badge.svg?branch=main)](https://github.com/mckelvey-labs/billing-support-troubleshooting-lab/actions/workflows/python-tests.yml)

A Python-based billing investigation and automated decision-support application demonstrating practical billing operations, invoice troubleshooting, payment investigation, business rules engineering, and automated software testing.

## Project Overview

This project simulates common billing support scenarios using fictional customer and invoice records loaded from an external CSV dataset.

A dedicated data ingestion module validates required fields, converts monetary values, rejects malformed records, and preserves valid records for downstream billing investigation.

The application combines billing operations knowledge with software engineering principles to automate invoice classification, identify potential billing discrepancies, recommend investigation actions, and support consistent case handling.

The project is designed as a foundation for future SQL integration, workflow automation, and AI-assisted billing support.

## Project Status

| Metric | Result |
|---|---:|
| Automated test methods | 37 |
| Billing support tests | 19 |
| Data loader tests | 18 |
| Passing tests | 37 |
| Test success rate | 100% |
| Test failures | 0 |
| Test errors | 0 |
| Classification categories | 8 |
| Synthetic invoice records | 9 |
| External Python dependencies | 0 |
| Automated testing modules | 2 |
| Continuous integration | GitHub Actions |

## Features

### Data Ingestion and Validation

- Loads invoice records from an external CSV dataset.
- Separates data ingestion from business investigation logic.
- Validates all five required invoice fields.
- Detects missing and whitespace-only field values.
- Converts monetary strings into numerical values.
- Rejects malformed monetary amounts.
- Detects and rejects NaN and infinite values.
- Preserves zero-dollar and negative-dollar amounts for investigation.
- Skips invalid records while continuing to process valid records.
- Generates record-specific validation warnings.
- Supports configurable CSV file paths.
- Uses Python's standard library without third-party dependencies.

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

## Application Architecture

The application separates data ingestion, validation, business logic, and user interaction into distinct responsibilities.

```text
External CSV Dataset (data/invoices.csv)
                  |
                  v
Data Ingestion Layer (data_loader.py)
                  |
                  v
Required-Field Validation
                  |
                  v
Monetary Conversion and Validation
                  |
          +-------+-------+
          |               |
          v               v
    Valid Records    Rejected Records
          |          Validation Warnings
          v
Business Logic (billing_support.py)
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

### Application Components

| Component | Responsibility |
|---|---|
| invoices.csv | External synthetic billing dataset |
| data_loader.py | CSV ingestion, data conversion, and validation |
| billing_support.py | Billing investigation, classification, recommendations, and user interface |
| test_billing_support.py | Automated business logic and integration testing |
| test_data_loader.py | Automated data ingestion and validation testing |
| python-tests.yml | Continuous integration and automated test execution |

The data ingestion layer rejects malformed records while allowing valid records to continue through the investigation pipeline.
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
- External data ingestion.
- Data validation and transformation.
- Fault-tolerant record processing.
- Numerical finiteness validation.
- Isolated testing with temporary directories.
- Synthetic CSV test fixtures.
- Automated validation warning verification.
- Continuous integration using GitHub Actions.

The duplicate-detection algorithm uses dictionary-based counting and sets to identify repeated transaction IDs with expected linear time complexity.

## Automated Testing

The application includes 37 automated test methods built with Python's standard `unittest` framework.

The testing architecture separates business logic testing from data ingestion and validation testing.

| Test Module | Test Methods |
|---|---:|
| test_billing_support.py | 19 |
| test_data_loader.py | 18 |
| Total | 37 |The application includes an automated testing suite built with Python's standard `unittest` framework.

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
- External CSV data ingestion.
- Monetary data type conversion.
- Missing invoice identifiers.
- Missing customer names.
- Missing monetary amounts.
- Missing payment statuses.
- Missing transaction identifiers.
- Whitespace-only field validation.
- Non-numeric monetary values.
- Unsupported currency formatting.
- NaN and infinite monetary values.
- Preservation of zero-dollar amounts.
- Preservation of negative amounts.
- Header-only CSV datasets.
- Mixed valid and invalid datasets.
- Multiple-record ingestion and aggregation.
- Validation warning accuracy.


### Testing Techniques

- Unit testing.
- Integration testing.
- Regression testing.
- Boundary testing.
- Negative testing.
- Parameterized testing using `subTest()`.
- Standard output capture.
- Test-driven development (TDD).
- Temporary directory management.
- Isolated CSV test fixtures.
- Automated test environment cleanup.
- Data ingestion validation testing.
- Fault-tolerance testing.
- Monetary data type verification.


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
|
|-- .github/
|   |-- workflows/
|       |-- python-tests.yml
|
|-- data/
|   |-- invoices.csv
|
|-- billing_support.py
|-- data_loader.py
|-- test_billing_support.py
|-- test_data_loader.py
|-- README.md
|-- .gitignore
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

From the project directory, execute the complete automated testing suite:

```bash
python -m unittest discover -v
```

Expected test summary:

```text
Ran 37 tests

OK
```

### Run Billing Support Tests Independently

```bash
python -m unittest test_billing_support -v
```

### Run Data Loader Tests Independently

```bash
python -m unittest test_data_loader -v
```

### Test Isolation

The data loader testing suite creates temporary CSV datasets for each test. Temporary directories are automatically removed after test execution.

This allows malformed data scenarios to be tested without modifying the primary invoice dataset.

### Continuous Integration

GitHub Actions automatically executes the complete automated testing suite when changes are pushed to the main branch or pull requests target the main branch.

The repository's status badge displays the current continuous integration workflow status.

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
- [x] External CSV data ingestion
- [x] Dedicated data loader module
- [x] Required-field validation
- [x] Monetary data conversion
- [x] Malformed record detection
- [x] Non-finite numerical value detection
- [x] Fault-tolerant record processing
- [x] Isolated CSV test fixtures
- [x] Automated data loader testing
- [x] Combined regression testing
- [ ] CSV data export
- [ ] SQL database integration
- [ ] Structured application logging
- [ ] REST API integration
- [x] Continuous integration with GitHub Actions
- [ ] AI-assisted billing support
- [ ] Large language model integration
- [ ] AI response evaluation
- [ ] Human-in-the-loop review workflows

## Current Limitations

- The application uses fictional billing records stored in an external CSV file.
- Classification is rule-based rather than machine learning or LLM-powered.
- Each invoice receives one primary classification.
- Potential duplicate transactions require human verification.
- CSV data is currently loaded during module initialization.
- Missing or inaccessible CSV files require improved exception handling.
- Monetary values use floating-point numbers rather than Decimal-based calculations.
- Invalid records are skipped rather than stored for subsequent investigation.
- Validation warnings are printed to the console rather than persistent audit logs.
- Database storage and CSV export have not yet been implemented.
- Automated tests do not cover every malformed data scenario or interactive menu behavior.
- Formal code coverage measurement has not yet been implemented.
- Investigation recommendations do not execute actual payment actions.
- The application is an educational prototype, not a production billing system.

## Data and Privacy

All demonstration records are fictional. No real customer, patient, employer, or confidential billing information is used.

This application is an educational software engineering project and is not intended to make autonomous financial or healthcare billing decisions in production environments.

## About

Developed by **McKelvey Labs** as part of a hands-on AI engineering and software development training program.

The project combines billing operations domain knowledge with Python development, automated decision support, software quality assurance, business process automation, and the foundations of AI engineering.