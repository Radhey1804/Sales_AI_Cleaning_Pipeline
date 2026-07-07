"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : data_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Controls the complete data cleaning pipeline.
==============================================================
"""

from modules.missing_value_cleaner import clean_missing_values
from modules.state_cleaner import clean_state
from modules.region_cleaner import clean_region
from modules.payment_method_cleaner import clean_payment_method
from modules.discount_cleaner import clean_discount


def clean_dataset(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "=" * 60)
    print("DATA CLEANING PIPELINE")
    print("=" * 60)

    # ======================================================
    # Missing Value Cleaning
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_missing_values(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # State Cleaning
    # ======================================================

    clean_df, cleaning_log = clean_state(
        clean_df,
        cleaning_log
    )

    # ======================================================
    # Region Cleaning
    # ======================================================

    clean_df, cleaning_log = clean_region(
        clean_df,
        cleaning_log
    )

    # ======================================================
    # Payment Method Cleaning
    # ======================================================

    clean_df, cleaning_log = clean_payment_method(
        clean_df,
        cleaning_log
    )

    # ======================================================
    # Discount Validation
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_discount(
        clean_df,
        cleaning_log,
        exception_report
    )

    print("\n" + "=" * 60)
    print("DATA CLEANING COMPLETED")
    print("=" * 60)

    return clean_df, cleaning_log, exception_report