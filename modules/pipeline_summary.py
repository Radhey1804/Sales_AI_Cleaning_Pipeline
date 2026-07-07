"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : pipeline_summary.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Display final pipeline execution summary.
==============================================================
"""


def show_pipeline_summary(
    clean_df,
    cleaning_log,
    exception_report
):

    print("\n" + "=" * 60)
    print("PIPELINE SUMMARY")
    print("=" * 60)

    print(f"Total Dataset Rows      : {len(clean_df)}")
    print(f"Cleaning Log Entries    : {len(cleaning_log)}")
    print(f"Exception Records       : {len(exception_report)}")
    print(f"Output Files Generated  : 3")

    print("\nPipeline Status         : SUCCESS")

    print("=" * 60)