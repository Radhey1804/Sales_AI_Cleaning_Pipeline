"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : customer_id_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Handle missing Customer_ID values.
==============================================================
"""

from modules.exception_logger import add_exception


def clean_customer_id(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Customer_ID")
    print("-" * 60)

    customer_mask = clean_df["Customer_ID"].isna()

    print(f"Missing Customer_ID : {customer_mask.sum()}")
    print("Action              : Added to Exception Report")
    print("Reason              : Business identifier cannot be generated.")

    for index in clean_df[customer_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Customer_ID",
            value="Blank",
            reason="Missing Customer ID",
            severity="High"
        )

    print(f"Exceptions Added    : {customer_mask.sum()}")

    return clean_df, cleaning_log, exception_report