"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : payment_date_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Handle missing Payment_Date values.
==============================================================
"""

from modules.exception_logger import add_exception


def clean_payment_date(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Payment_Date")
    print("-" * 60)

    payment_mask = clean_df["Payment_Date"].isna()

    print(f"Missing Payment_Date : {payment_mask.sum()}")
    print("Action               : Added to Exception Report")
    print("Reason               : Payment date cannot be generated automatically.")

    for index in clean_df[payment_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Payment_Date",
            value="Blank",
            reason="Missing Payment Date",
            severity="Medium"
        )

    print(f"Exceptions Added     : {payment_mask.sum()}")

    return clean_df, cleaning_log, exception_report