# Sales AI Cleaning Pipeline

## Project Overview

The Sales AI Cleaning Pipeline is a Python-based ETL (Extract, Transform, Load) project developed to automate the cleaning, validation, and exception handling of sales datasets before reporting and business analysis.

The pipeline follows a modular architecture where each data quality rule is implemented as an independent Python module. Instead of guessing or modifying unrecoverable business data, the system records those records in an Exception Report while maintaining a complete audit trail through a Cleaning Log.

---

## Project Objectives

- Automate repetitive data cleaning tasks
- Standardize business data
- Validate business rules
- Handle unrecoverable records through exception reporting
- Generate a clean dataset ready for analysis
- Maintain complete cleaning logs for audit purposes

---

## Features

### Dataset Profiling

- Dataset overview
- Missing value summary
- Memory usage analysis
- Column profiling

### Missing Value Handling

- Invoice ID
- Customer ID
- Payment Date
- Invoice Amount
- Cost
- Profit

### Data Standardization

- State correction using City
- Region correction using State
- Payment Method standardization

### Data Validation

- Discount validation

### Exception Handling

Instead of generating incorrect business values, the pipeline records unrecoverable records in an Exception Report.

### Audit Logging

Every cleaning activity is recorded in a Cleaning Log including:

- Column cleaned
- Action performed
- Rows affected
- Status
- Remarks

---

## Project Workflow

```
Raw Sales Dataset
        │
        ▼
Dataset Profiling
        │
        ▼
Missing Value Handling
        │
        ▼
Data Standardization
        │
        ▼
Business Rule Validation
        │
        ▼
Exception Handling
        │
        ▼
Export Results
```

---

## Project Structure

```
Sales_AI_Project/

├── Documentation/
├── Input/
├── Output/
├── modules/
│
├── main.py
├── config.py
├── README.md
```

---

## Technologies Used

- Python
- Pandas
- VS Code

---

## Output Files

The pipeline automatically generates:

- Cleaned_Sales_Data.csv
- Cleaning_Log.csv
- Exception_Report.csv

---

## Business Philosophy

This project follows a simple principle:

> **Never guess business data.**

Whenever a value cannot be recovered using a valid business rule, it is added to the Exception Report instead of being modified automatically.

---

## Future Improvements

- Automatic file detection
- Configuration-driven cleaning rules
- Windows Task Scheduler integration
- Dashboard integration
- Email notification after pipeline completion
- Database connectivity (SQL Server / MySQL)

---

## Author

**Radhey Takale**

Data Analyst | Python | SQL | Excel | Power BI