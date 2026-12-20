# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV_FILE = BASE / "sales_data.csv"

def create_sample_data():
    data = [
        [1001, "2026-01-03", "North", "Electronics", "Mouse", 3, 500],
        [1002, "2026-01-04", "South", "Furniture", "Chair", 2, 2500],
        [1003, "2026-01-05", "East", "Electronics", "Keyboard", 4, 900],
        [1004, "2026-01-06", "West", "Stationery", "Notebook", 10, 60],
        [1005, "2026-01-07", "North", "Furniture", "Desk", 1, 6500],
        [1006, "2026-01-08", "South", "Electronics", "Monitor", 2, 8500],
        [1007, "2026-01-09", "East", "Stationery", "Pen", 20, 15],
        [1008, "2026-01-10", "West", "Furniture", "Chair", 3, 2500],
        [1009, "2026-01-11", "North", "Electronics", "Mouse", 5, 500],
        [1010, "2026-01-12", "South", "Stationery", "Notebook", 8, 60],
        [1011, "2026-01-13", "East", "Furniture", "Desk", 2, 6500],
        [1012, "2026-01-14", "West", "Electronics", "Keyboard", 3, 900],
        [1013, "2026-01-15", "North", "Stationery", "Pen", None, 15],
        [1014, "2026-01-16", "South", "Furniture", "Chair", 1, None],
        [1015, "2026-01-17", None, "Electronics", "Monitor", 1, 8500],
        [1016, "2026-01-18", "East", "Stationery", "Notebook", 5, 60],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # exactly two duplicate rows
    df.to_csv(CSV_FILE, index=False)

def main():
    create_sample_data()
    df = pd.read_csv(CSV_FILE)
    print("Original rows:", len(df))
    df = df.drop_duplicates().copy()
    print("After duplicate removal:", len(df))

    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Series arithmetic and index alignment.
    units = df["Units_Sold"]
    prices = df["Unit_Price"]
    df["Total_Sales"] = units.mul(prices).round(2)

    print("\n--- LOC FILTER: North region ---")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\n--- ILOC FILTER: First five rows ---")
    print(df.iloc[:5, :])

    print("\n--- GROUPED SUMMARY BY REGION ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- GROUPED SUMMARY BY CATEGORY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

    df.to_csv(BASE / "cleaned_sales_data.csv", index=False)
    print("\nCleaned data saved to cleaned_sales_data.csv")

if __name__ == "__main__":
    main()
