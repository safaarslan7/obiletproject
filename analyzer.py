import pandas as pd


def create_summary(df):
    summary = {
        "total_journeys": len(df),
        "min_price": df["price"].min() if not df.empty else None,
        "max_price": df["price"].max() if not df.empty else None,
        "avg_price": df["price"].mean() if not df.empty else None,
    }
    return summary
