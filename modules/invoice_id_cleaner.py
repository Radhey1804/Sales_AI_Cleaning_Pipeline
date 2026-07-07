"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : invoice_id_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Handle missing Invoice_ID values.
==============================================================
"""

from modules.exception_logger import add_exception


def clean_invoice_id(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Invoice_ID")
    print("-" * 60)

    invoice_mask = clean_df["Invoice_ID"].isna()

    print(f"Missing Invoice_ID : {invoice_mask.sum()}")
    print("Action             : Added to Exception Report")
    print("Reason             : Business identifier cannot be generated.")

    for index in clean_df[invoice_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Invoice_ID",
            value="Blank",
            reason="Missing Invoice ID",
            severity="High"
        )

    print(f"Exceptions Added   : {invoice_mask.sum()}")

    return clean_df, cleaning_log, exception_report