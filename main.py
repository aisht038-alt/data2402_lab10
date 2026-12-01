import pandas as pd

def task1_load_explore():
    prices_df = pd.read_csv("prices.csv")
    trades_df = pd.read_csv("trades.csv")

    print("===== prices.csv =====")
    print(prices_df.head(), "\n")
    print("Shape (rows, cols):", prices_df.shape)
    print("Columns:", list(prices_df.columns))
    print("Data types:\n", prices_df.dtypes, "\n")
    print("Missing values:\n", prices_df.isna().sum(), "\n")

    print("===== trades.csv =====")
    print(trades_df.head(), "\n")
    print("Shape (rows, cols):", trades_df.shape)
    print("Columns:", list(trades_df.columns))
    print("Data types:\n", trades_df.dtypes, "\n")
    print("Missing values:\n", trades_df.isna().sum(), "\n")

    print("Grouping columns: 'stock' (prices + trades), 'purchase_date' (trades)")
    print("Value columns: 'qty' (trades), 'price' (prices)")
    return prices_df, trades_df