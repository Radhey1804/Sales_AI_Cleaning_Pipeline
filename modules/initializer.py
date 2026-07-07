"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : initializer.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Creates the working dataset, cleaning log,
    and exception report.
==============================================================
"""

import pandas as pd


def initialize_project(df):

    print("\n" + "=" * 60)
    print("INITIALIZING PROJECT")
    print("=" * 60)

    # ======================================================
    # Working Copy
    # ======================================================

    clean_df = df.copy()

    # ======================================================
    # Cleaning Log
    # ======================================================

    cleaning_log = pd.DataFrame(columns=[
        "Column_Name",
        "Action",
        "Rows_Affected",
        "Status",
        "Remarks"
    ])

    # ======================================================
    # Exception Report
    # ======================================================

    exception_report = pd.DataFrame(columns=[
        "Row_Number",
        "Column_Name",
        "Current_Value",
        "Reason",
        "Severity"
    ])

    print("✓ Working Copy Created")
    print("✓ Cleaning Log Created")
    print("✓ Exception Report Created")

    return clean_df, cleaning_log, exception_report