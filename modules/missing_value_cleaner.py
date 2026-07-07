"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : missing_value_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Controls all missing value cleaning modules.
==============================================================
"""

from modules.invoice_id_cleaner import clean_invoice_id
from modules.customer_id_cleaner import clean_customer_id
from modules.payment_date_cleaner import clean_payment_date
from modules.invoice_amount_cleaner import clean_invoice_amount
from modules.cost_cleaner import clean_cost
from modules.profit_cleaner import clean_profit


def clean_missing_values(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "=" * 60)
    print("MISSING VALUE CLEANING")
    print("=" * 60)

    # ======================================================
    # Missing Value Summary
    # ======================================================

    print("\nMissing Value Summary")
    print("-" * 60)

    missing_columns = clean_df.isna().sum()

    for column, count in missing_columns.items():

        if count > 0:
            print(f"{column:<20}: {count}")

    # ======================================================
    # Invoice_ID
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_invoice_id(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Customer_ID
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_customer_id(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Payment_Date
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_payment_date(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Invoice_Amount
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_invoice_amount(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Cost
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_cost(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Profit
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_profit(
        clean_df,
        cleaning_log,
        exception_report
    )

    print("\n✓ Missing Value Cleaning Completed")

    return clean_df, cleaning_log, exception_report