
import sys
from pathlib import Path

import pandas as pd
import pytest
import great_expectations as gx

from great_expectations.core.batch import Batch
from great_expectations.execution_engine import PandasExecutionEngine
from great_expectations.validator.validator import Validator


# ==================================================
# Project configuration
# ==================================================

ROOT = Path(__file__).resolve().parents[2]

DATASETS = [
    ROOT / "data/raw/train.csv",
    ROOT / "data/raw/eval.csv",
    ROOT / "data/raw/holdout.csv",
]


# ==================================================
# Data validation
# ==================================================

def validate_data(path: Path):
    """Validate dataset quality using Great Expectations."""

    df = pd.read_csv(path)

    # 1. Basic sanity checks on date and ZIP formatting

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    assert df["date"].notna().all(), "Invalid or missing dates"

    assert df["date"].between(
        "2010-01-01",
        "2025-12-31"
    ).all(), "Dates out of expected range"

    df["zipcode_str"] = (
        df["zipcode"].astype(str).str.zfill(5)
    )

    # 2. Create an ephemeral DataContext

    context = gx.get_context(mode="ephemeral")

    # 3. Wrap DataFrame in Validator via a Batch

    batch = Batch(data=df)

    validator = Validator(
        execution_engine=PandasExecutionEngine(),
        batches=[batch],
        data_context=context,
    )

    # 4. Define expectations

    validator.expect_column_values_to_not_be_null("price")

    validator.expect_column_values_to_be_between(
        "price",
        min_value=1_000,
        max_value=12_000_000
    )

    # Housing market indicators

    validator.expect_column_quantile_values_to_be_between(
            column="median_sale_price",
            quantile_ranges={
                "quantiles": [0.50, 0.90, 0.99, 0.999],
                "value_ranges": [
                    [0, 5_000_000],
                    [0, 10_000_000],
                    [0, 15_000_000],
                    [0, 30_000_000],
                ],
            },
        )
    

    validator.expect_column_quantile_values_to_be_between(
        column="median_list_price",
        quantile_ranges={
            "quantiles": [0.50, 0.90, 0.99, 0.999],
            "value_ranges": [
                [0, 5_000_000],
                [0, 10_000_000],
                [0, 15_000_000],
                [0, 30_000_000],
            ],
        },
    )

    validator.expect_column_values_to_be_between(
        "homes_sold",
        min_value=0
    )

    validator.expect_column_values_to_be_between(
        "pending_sales",
        min_value=0
    )

    validator.expect_column_values_to_be_between(
        "median_dom",
        min_value=0,
        max_value=10_000
    )

    validator.expect_column_values_to_be_between(
        "avg_sale_to_list",
        min_value=0,
        max_value=2.0
    )

    # Location

    validator.expect_column_values_to_not_be_null("city_full")

    validator.expect_column_value_lengths_to_equal(
        "zipcode_str",
        5
    )

    # Demographics

    validator.expect_column_values_to_be_between(
        "Total Population",
        min_value=0
    )

    validator.expect_column_values_to_be_between(
        "Median Age",
        min_value=0,
        max_value=120
    )

    # Property valuation

    validator.expect_column_values_to_be_between(
        "Median Home Value",
        min_value=0
    )

    # 5. Run validation

    return validator.validate()


# ==================================================
# Pytest
# ==================================================

@pytest.mark.parametrize(
    "dataset_path",
    DATASETS,
    ids=["train", "eval", "holdout"]
)
def test_data_validation(dataset_path):
    """Test data quality for each dataset."""

    # Check dataset existence

    assert dataset_path.exists(), (
        f"Dataset not found: {dataset_path}"
    )

    # Execute validation

    results = validate_data(dataset_path)

    total = len(results["results"])

    passed = sum(
        result["success"]
        for result in results["results"]
    )

    failed = total - passed

    print(
        f"\n{dataset_path.name}: "
        f"{passed}/{total} checks passed"
    )

    # Report failed expectations

    if failed:

        print("\nFailed expectations:")

        for result in results["results"]:

            if not result["success"]:

                config = result["expectation_config"]

                column = config.kwargs.get("column", "N/A")

                expectation_type = config.type

                kwargs = {
                    key: value
                    for key, value in config.kwargs.items()
                    if key != "column"
                }

                print(
                    f"  - {expectation_type} "
                    f"on column '{column}' "
                    f"with params: {kwargs}"
                )

                details = result.get("result", {})

                if "observed_value" in details:
                    print(
                        f"    Observed: "
                        f"{details['observed_value']}"
                    )

                if (
                    "element_count" in details
                    and "unexpected_count" in details
                ):
                    print(
                        f"    Unexpected count: "
                        f"{details['unexpected_count']}/"
                        f"{details['element_count']}"
                    )

    # Final assertion

    assert results["success"], (
        f"{failed}/{total} expectations failed "
        f"for {dataset_path.name}"
    )