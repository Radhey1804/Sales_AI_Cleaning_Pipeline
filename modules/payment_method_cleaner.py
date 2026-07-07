"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : payment_method_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Standardize Payment Method values.
==============================================================
"""

from modules.logger import add_log


def clean_payment_method(clean_df, cleaning_log):

    print("\n" + "=" * 60)
    print("PAYMENT METHOD CLEANING")
    print("=" * 60)

    payment_method_map = {
        "Google Pay": "UPI",
        "Phone Pe": "UPI"
    }

    rows_updated = 0

    for old_value, new_value in payment_method_map.items():

        mask = clean_df["Payment_Method"].eq(old_value)

        rows_updated += mask.sum()

        clean_df.loc[mask, "Payment_Method"] = new_value

    print(f"Rows Corrected : {rows_updated}")

    cleaning_log = add_log(
        cleaning_log,
        column_name="Payment_Method",
        action="Standardized Payment Method",
        rows_affected=int(rows_updated),
        status="Completed",
        remarks="Google Pay and Phone Pe converted to UPI."
    )

    print("✓ Payment Method Cleaning Completed")

    return clean_df, cleaning_log