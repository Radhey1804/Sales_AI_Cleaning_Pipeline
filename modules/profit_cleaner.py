"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : profit_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Handle missing Profit values by adding them to the
    Exception Report.
==============================================================
"""

from modules.exception_logger import add_exception
from modules.logger import add_log


def clean_profit(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Profit")
    print("-" * 60)

    profit_mask = clean_df["Profit"].isna()

    print(f"Missing Profit : {profit_mask.sum()}")
    print("Action         : Added to Exception Report")
    print("Reason         : Profit cannot be recovered automatically.")

    for index in clean_df[profit_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Profit",
            value="Blank",
            reason="Profit cannot be recovered",
            severity="High"
        )

    cleaning_log = add_log(
        cleaning_log,
        column_name="Profit",
        action="Exception Report",
        rows_affected=int(profit_mask.sum()),
        status="Completed",
        remarks="Missing Profit values added to Exception Report."
    )

    print(f"Exceptions Added : {profit_mask.sum()}")

    return clean_df, cleaning_log, exception_report