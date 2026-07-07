"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : logger.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Create and update the cleaning log.
==============================================================
"""

import pandas as pd


def initialize_cleaning_log():
    """
    Create an empty cleaning log.
    """

    cleaning_log = pd.DataFrame(
        columns=[
            "Column_Name",
            "Action",
            "Rows_Affected",
            "Status",
            "Remarks"
        ]
    )

    print("\nCleaning Log Initialized.")

    return cleaning_log


def add_log(
    cleaning_log,
    column_name,
    action,
    rows_affected,
    status,
    remarks
):
    """
    Add one record to the cleaning log.
    """

    new_record = pd.DataFrame({
        "Column_Name": [column_name],
        "Action": [action],
        "Rows_Affected": [rows_affected],
        "Status": [status],
        "Remarks": [remarks]
    })

    cleaning_log = pd.concat(
        [cleaning_log, new_record],
        ignore_index=True
    )

    return cleaning_log