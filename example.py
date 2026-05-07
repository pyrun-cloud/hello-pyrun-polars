# Welcome to PyRun!

# To help you get started, we have included a small example
# showcasing how to use Polars.

# To install more packages, please edit the environment.yml
# file found in the .pyrun directory.

import polars as pl


def main():
    pl.Config.set_tbl_rows(10)
    pl.Config.set_fmt_str_lengths(24)

    sales = pl.DataFrame(
        {
            "region": ["US", "US", "EU", "EU", "APAC", "APAC"],
            "product": ["Laptop", "Mouse", "Laptop", "Keyboard", "Mouse", "Keyboard"],
            "units": [3, 10, 2, 5, 7, 4],
            "price": [1200, 25, 1100, 80, 30, 75],
        }
    )

    print(f"Welcome to the PyRun Polars example pipeline!")
    print("\nRaw data:")
    print(sales)

    report = (
        sales.lazy()
        .with_columns((pl.col("units") * pl.col("price")).alias("revenue"))
        .group_by("region")
        .agg(
            pl.col("revenue").sum().alias("total_revenue"),
            pl.col("units").sum().alias("units_sold"),
            pl.col("product").n_unique().alias("unique_products"),
        )
        .sort("total_revenue", descending=True)
        .collect()
    )

    print("\nAggregated report:")
    print(report)

    eu_products = (
        sales.filter(pl.col("region") == "EU")
        .select(["product", "units", "price"])
        .sort("price", descending=True)
    )

    print("\nEU products:")
    print(eu_products)


if __name__ == "__main__":
    main()
