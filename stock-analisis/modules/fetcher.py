import yfinance
import pandas as pd


def fetch_stock(symbol: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    """
    Fetch historical stock data for a given symbol.

    Parameters:
    symbol (str): The stock ticker symbol.
    period (str): The period over which to fetch data (default is "6mo").
    interval (str): The data interval (default is "1d").

    Returns:
    pd.DataFrame: DataFrame containing the historical stock data.
    """
    try:
        stock_data = yfinance.Ticker(symbol.upper() + ".JK")
        hist = stock_data.history(period=period, interval=interval)
        return hist
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return pd.DataFrame()


def fetch_multiple_stocks(
    symbols: list, period: str = "6mo", interval: str = "1d"
) -> dict:
    """
    Fetch historical stock data for multiple symbols.

    Parameters:
    symbols (list): List of stock ticker symbols.
    period (str): The period over which to fetch data (default is "6mo").
    interval (str): The data interval (default is "1d").

    Returns:
    dict: Dictionary with symbols as keys and their corresponding DataFrames as values.
    """
    stock_data_dict = {}
    for symbol in symbols:
        stock_data_dict[symbol] = fetch_stock(symbol, period, interval)
    return stock_data_dict
