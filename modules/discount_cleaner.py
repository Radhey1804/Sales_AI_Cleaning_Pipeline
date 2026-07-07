"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : discount_validator.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Validate Discount values and add invalid
    records to Exception Report.
==============================================================
"""

from modules.exception_logger import add_exception
from modules.logger import add_log


def clean_discount(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "=" * 60)
    print("DISCOUNT VALIDATION")
    print("=" * 60)

    valid_discounts = [0, 5, 10, 15, 20]

    invalid_mask = ~clean_df["Discount"].isin(valid_discounts)

    invalid_count = invalid_mask.sum()

    print(f"Invalid Discount Records : {invalid_count}")

    for index in clean_df[invalid_mask].index:

        exception_report = add_exception(
            exception_report=exception_report,
            row_number=index + 1,
            column_name="Discount",
            value=clean_df.at[index, "Discount"],
            reason="Invalid Discount Value",
            severity="High"
        )

    cleaning_log = add_log(
        cleaning_log,
        column_name="Discount",
        action="Validation",
        rows_affected=int(invalid_count),
        status="Completed",
        remarks="Invalid discount values added to Exception Report."
    )

    print(f"Exceptions Added : {invalid_count}")

    return clean_df, cleaning_log, exception_report