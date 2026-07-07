"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : exception_logger.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Stores rows that require business review.
==============================================================
"""

import pandas as pd


def add_exception(
    exception_report,
    row_number,
    column_name,
    value,
    reason,
    severity
):
    """
    Add one exception to the Exception Report.
    """

    new_row = pd.DataFrame([{
        "Row_Number": row_number,
        "Column_Name": column_name,
        "Current_Value": value,
        "Reason": reason,
        "Severity": severity
    }])

    exception_report = pd.concat(
        [exception_report, new_row],
        ignore_index=True
    )

    return exception_report