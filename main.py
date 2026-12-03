import pandas as pd

def task1_load_explore(file_one: str, file_two: str):

    prices_df = pd.read_csv(file_one)
    trades_df = pd.read_csv(file_two)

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

def task2_group_trades(trades_df):

    trades = trades_df
    trades["purchase_date"] = pd.to_datetime(trades["purchase_date"])

    # Part A: by stock. qty NaN is skipped by sum/mean; count of trade_id = number of trades
    by_stock = trades.groupby("stock").agg(
        total_qty=("qty", "sum"),
        avg_qty=("qty", "mean"),
        num_trades=("trade_id", "count"),
    )

    # Part B: by purchase date
    by_date = trades.groupby("purchase_date").agg(
        total_qty=("qty", "sum"),
        num_trades=("trade_id", "count"),
        avg_qty=("qty", "mean"),
    )

    print("Part A - by stock:\n", by_stock, "\n")
    print("Part B - by purchase date:\n", by_date, "\n")
    print("Highest total quantity (stock):", by_stock["total_qty"].idxmax())
    print("Highest total quantity (date):", by_date["total_qty"].idxmax().date())
    top = by_date["num_trades"].max()
    print("Most trades:", [d.date() for d in by_date.index[by_date["num_trades"] == top]],
          f"({top} trades)")
    return by_stock, by_date

def task3_group_prices(prices_df):

    result = prices_df.groupby("stock")["price"].agg(["mean", "min", "max"])
    result["range"] = result["max"] - result["min"]

    print(result, "\n")
    print("Highest average price:", result["mean"].idxmax())
    print("Widest price range:", result["range"].idxmax())
    return result

def task4_group_multiple_columns(trades_df):
    
    trades = trades_df
    trades["purchase_date"] = pd.to_datetime(trades["purchase_date"])

    result = trades.groupby(["stock", "purchase_date"]).agg(
        total_qty=("qty", "sum"),
        num_trades=("trade_id", "count"),
        avg_qty=("qty", "mean"),
    )
    print(result)
    return result

def main() -> None:

    file_one = ('prices.csv')
    file_two = ('trades.csv')

    prices_df, trades_df = task1_load_explore(file_one, file_two)
    task2_group_trades(trades_df)
    task3_group_prices(prices_df)
    task4_group_multiple_columns(trades_df)

if __name__ == '__main__':
    main()