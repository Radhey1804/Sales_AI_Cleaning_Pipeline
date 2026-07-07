"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : main.py
Author  : Radhey Takale
Version : 1.1

Purpose:
    Main entry point of the Sales AI Cleaning Pipeline.
==============================================================
"""

from modules.loader import load_dataset
from modules.initializer import initialize_project
from modules.profiler import profile_dataset
from modules.data_cleaner import clean_dataset
from modules.exporter import export_dataset
from modules.pipeline_summary import show_pipeline_summary


def main():

    print("=" * 60)
    print("SALES AI CLEANING PIPELINE")
    print("=" * 60)

    # ======================================================
    # Load Dataset
    # ======================================================

    df = load_dataset()

    # ======================================================
    # Initialize Project
    # ======================================================

    clean_df, cleaning_log, exception_report = initialize_project(df)

    # ======================================================
    # Dataset Profiling
    # ======================================================

    profile_dataset(clean_df)

    # ======================================================
    # Data Cleaning Pipeline
    # ======================================================

    clean_df, cleaning_log, exception_report = clean_dataset(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Export Project Files
    # ======================================================

    export_dataset(
        clean_df,
        cleaning_log,
        exception_report
    )

    # ======================================================
    # Pipeline Summary
    # ======================================================

    show_pipeline_summary(
        clean_df,
        cleaning_log,
        exception_report
    )

    print("\nPipeline Completed Successfully.")


if __name__ == "__main__":
    main()