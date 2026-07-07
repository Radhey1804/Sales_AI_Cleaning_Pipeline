"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : config.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Stores all project folder paths and file locations.
==============================================================
"""

from pathlib import Path

# ==========================================================
# PROJECT ROOT
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent

# ==========================================================
# INPUT
# ==========================================================

INPUT_DIR = PROJECT_ROOT / "Input"

RAW_DATA_FILE = INPUT_DIR / "sales_ai_workflow_raw_1000.csv"

# ==========================================================
# OUTPUT
# ==========================================================

OUTPUT_DIR = PROJECT_ROOT / "Output"

# ==========================================================
# VERIFY PROJECT
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("CONFIGURATION")
    print("=" * 60)

    print(f"Project Root : {PROJECT_ROOT}")
    print(f"Input Folder : {INPUT_DIR}")
    print(f"Dataset Path : {RAW_DATA_FILE}")
    print(f"Output Folder: {OUTPUT_DIR}")

    print("\nConfiguration Loaded Successfully")