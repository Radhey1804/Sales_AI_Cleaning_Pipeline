"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : exporter.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Export cleaned dataset, cleaning log,
    and exception report.
==============================================================
"""

from config import OUTPUT_DIR


def export_dataset(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "=" * 60)
    print("EXPORTING PROJECT FILES")
    print("=" * 60)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # ======================================================
    # Cleaned Dataset
    # ======================================================

    clean_df.to_csv(
        OUTPUT_DIR / "Cleaned_Sales_Data.csv",
        index=False
    )

    # ======================================================
    # Cleaning Log
    # ======================================================

    cleaning_log.to_csv(
        OUTPUT_DIR / "Cleaning_Log.csv",
        index=False
    )

    # ======================================================
    # Exception Report
    # ======================================================
    
    exception_report.to_csv(
        OUTPUT_DIR / "Exception_Report.csv",
        index=False
    )

    print("✓ Cleaned_Sales_Data.csv Exported")
    print("✓ Cleaning_Log.csv Exported")
    print("✓ Exception_Report.csv Exported")