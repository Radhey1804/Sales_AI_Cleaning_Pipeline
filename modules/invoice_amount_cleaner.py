"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : invoice_amount_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Recover missing Invoice_Amount values.
==============================================================
"""

from modules.exception_logger import add_exception
from modules.logger import add_log


def clean_invoice_amount(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "-" * 60)
    print("Column : Invoice_Amount")
    print("-" * 60)

    valid_discount = [0, 5, 10, 15, 20]

    recovered_rows = 0
    exception_rows = 0

    invoice_mask = clean_df["Invoice_Amount"].isna()

    for index in clean_df[invoice_mask].index:

        quantity = clean_df.at[index, "Quantity"]
        unit_price = clean_df.at[index, "Unit_Price"]
        discount = clean_df.at[index, "Discount"]

        # ==================================================
        # Recover Invoice Amount
        # ==================================================

        if quantity > 0 and discount in valid_discount:

            invoice_amount = (
                quantity *
                unit_price *
                (1 - discount / 100)
            )

            clean_df.at[index, "Invoice_Amount"] = round(invoice_amount, 2)

            recovered_rows += 1

        # ==================================================
        # Quantity = 0
        # ==================================================

        elif quantity == 0:

            exception_report = add_exception(
                exception_report,
                index + 1,
                "Invoice_Amount",
                "Blank",
                "Quantity is Zero",
                "Medium"
            )

            exception_rows += 1

        # ==================================================
        # Invalid Discount
        # ==================================================

        else:

            exception_report = add_exception(
                exception_report,
                index + 1,
                "Invoice_Amount",
                "Blank",
                "Invalid Discount",
                "High"
            )

            exception_rows += 1

    print(f"Recovered Rows : {recovered_rows}")
    print(f"Exception Rows : {exception_rows}")

    cleaning_log = add_log(
        cleaning_log,
        column_name="Invoice_Amount",
        action="Recovered Missing Values",
        rows_affected=recovered_rows,
        status="Completed",
        remarks="Recovered using Quantity, Unit Price and Discount."
    )

    return clean_df, cleaning_log, exception_report