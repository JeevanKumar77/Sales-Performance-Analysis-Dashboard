from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    # Locate files relative to this Python script
    base_folder = Path(__file__).resolve().parent
    input_file = base_folder / "sales_clean_data.csv"
    output_file = base_folder / "cleaned_sales.csv"
    summary_file = base_folder / "sales_summary.xlsx"
    charts_folder = base_folder / "charts"

    charts_folder.mkdir(exist_ok=True)

    if not input_file.exists():
        raise FileNotFoundError(
            f"Dataset not found: {input_file}\n"
            "Place sales_clean_data.csv inside the Python folder."
        )

    # Load dataset
    df = pd.read_csv(input_file)

    print("Dataset loaded successfully")
    print("\nFirst 5 rows:")
    print(df.head())

    # Basic checks
    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    # Remove duplicate rows
    df = df.drop_duplicates().copy()

    # Convert numeric columns
    numeric_columns = [
        "Sales_Amount",
        "Quantity_Sold",
        "Discount",
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Convert date column
    if "Sale_Date" in df.columns:
        df["Sale_Date"] = pd.to_datetime(df["Sale_Date"], errors="coerce")
        df["Month"] = df["Sale_Date"].dt.to_period("M").astype(str)

    # Remove rows missing essential values
    essential_columns = [
        column
        for column in ["Sales_Amount", "Region", "Product_Category"]
        if column in df.columns
    ]

    df = df.dropna(subset=essential_columns)

    # Overall metrics
    total_sales = df["Sales_Amount"].sum()
    total_orders = len(df)
    average_sales = df["Sales_Amount"].mean()

    if "Quantity_Sold" in df.columns:
        total_quantity = df["Quantity_Sold"].sum()
    else:
        total_quantity = 0

    print("\nOverall Summary")
    print(f"Total Sales: {total_sales:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Average Sales: {average_sales:,.2f}")
    print(f"Total Quantity Sold: {total_quantity:,.0f}")

    # Analysis tables
    region_summary = (
        df.groupby("Region", as_index=False)
        .agg(
            Total_Sales=("Sales_Amount", "sum"),
            Total_Orders=("Sales_Amount", "size"),
            Average_Sales=("Sales_Amount", "mean"),
        )
        .sort_values("Total_Sales", ascending=False)
    )

    category_summary = (
        df.groupby("Product_Category", as_index=False)
        .agg(
            Total_Sales=("Sales_Amount", "sum"),
            Total_Orders=("Sales_Amount", "size"),
        )
        .sort_values("Total_Sales", ascending=False)
    )

    sales_rep_summary = (
        df.groupby("Sales_Rep", as_index=False)
        .agg(
            Total_Sales=("Sales_Amount", "sum"),
            Total_Orders=("Sales_Amount", "size"),
        )
        .sort_values("Total_Sales", ascending=False)
    )

    if "Month" in df.columns:
        monthly_summary = (
            df.groupby("Month", as_index=False)
            .agg(Total_Sales=("Sales_Amount", "sum"))
            .sort_values("Month")
        )
    else:
        monthly_summary = pd.DataFrame()

    print("\nSales by Region:")
    print(region_summary)

    print("\nSales by Product Category:")
    print(category_summary)

    print("\nTop Sales Representatives:")
    print(sales_rep_summary.head(10))

    # Save cleaned data
    df.to_csv(output_file, index=False)

    # Save summary tables to Excel
    with pd.ExcelWriter(summary_file, engine="openpyxl") as writer:
        region_summary.to_excel(
            writer,
            sheet_name="Region Summary",
            index=False,
        )
        category_summary.to_excel(
            writer,
            sheet_name="Category Summary",
            index=False,
        )
        sales_rep_summary.to_excel(
            writer,
            sheet_name="Sales Rep Summary",
            index=False,
        )

        if not monthly_summary.empty:
            monthly_summary.to_excel(
                writer,
                sheet_name="Monthly Summary",
                index=False,
            )

    # Chart 1: Sales by Region
    plt.figure(figsize=(8, 5))
    plt.bar(region_summary["Region"], region_summary["Total_Sales"])
    plt.title("Total Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig(charts_folder / "sales_by_region.png", dpi=300)
    plt.close()

    # Chart 2: Sales by Product Category
    plt.figure(figsize=(9, 5))
    plt.bar(
        category_summary["Product_Category"],
        category_summary["Total_Sales"],
    )
    plt.title("Total Sales by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(charts_folder / "sales_by_category.png", dpi=300)
    plt.close()

    # Chart 3: Top 10 Sales Representatives
    top_representatives = sales_rep_summary.head(10)

    plt.figure(figsize=(9, 5))
    plt.bar(
        top_representatives["Sales_Rep"],
        top_representatives["Total_Sales"],
    )
    plt.title("Top 10 Sales Representatives")
    plt.xlabel("Sales Representative")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(charts_folder / "top_sales_representatives.png", dpi=300)
    plt.close()

    # Chart 4: Monthly Sales Trend
    if not monthly_summary.empty:
        plt.figure(figsize=(10, 5))
        plt.plot(
            monthly_summary["Month"],
            monthly_summary["Total_Sales"],
            marker="o",
        )
        plt.title("Monthly Sales Trend")
        plt.xlabel("Month")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(charts_folder / "monthly_sales_trend.png", dpi=300)
        plt.close()

    print("\nPython analysis completed successfully.")
    print(f"Cleaned dataset saved as: {output_file.name}")
    print(f"Excel summary saved as: {summary_file.name}")
    print(f"Charts saved inside: {charts_folder.name}")


if __name__ == "__main__":
    main()