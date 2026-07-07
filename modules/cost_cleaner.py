"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : cost_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Handle missing Cost values by adding them to the
    Exception Report.
==============================================================
"""

from modules.exception_logger import add_exception
from modules.logger import add_log


def clean_cost(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Cost")
    print("-" * 60)

    cost_mask = clean_df["Cost"].isna()

    print(f"Missing Cost : {cost_mask.sum()}")
    print("Action       : Added to Exception Report")
    print("Reason       : Cost cannot be recovered automatically.")

    for index in clean_df[cost_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Cost",
            value="Blank",
            reason="Cost cannot be recovered",
            severity="High"
        )

    cleaning_log = add_log(
        cleaning_log,
        column_name="Cost",
        action="Exception Report",
        rows_affected=int(cost_mask.sum()),
        status="Completed",
        remarks="Missing Cost values added to Exception Report."
    )

    print(f"Exceptions Added : {cost_mask.sum()}")

    return clean_df, cleaning_log, exception_report