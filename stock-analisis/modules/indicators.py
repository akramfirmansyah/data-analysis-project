import pandas as pd
import numpy as np
import pandas_ta as ta


def default_indicator_settings(data: pd.DataFrame) -> pd.DataFrame:
    """
    Apply default indicator settings to the DataFrame.

    Parameters:
    data (pd.DataFrame): The input DataFrame containing stock data.

    Returns:
    pd.DataFrame: DataFrame with default indicators applied.
    """
    data = moving_average(data, window=20, column="Close")
    data = moving_average(data, window=50, column="Close")
    data = volume_moving_average(data, window=20, column="Volume")
    data = macd(data, fast=12, slow=26, signal=9, column="Close")
    data = relative_strength_index(data, window=14, column="Close")
    return data


def moving_average(
    data: pd.DataFrame, window: int = 20, column: str = "Close"
) -> pd.DataFrame:
    """
    Calculate the moving average for a given column in the DataFrame.

    Parameters:
    data (pd.DataFrame): The input DataFrame containing stock data.
    window (int): The window size for the moving average.
    column (str): The column name on which to calculate the moving average.

    Returns:
    pd.DataFrame: DataFrame with an additional column for the moving average.
    """
    data[f"MA_{window}"] = data[column].rolling(window=window).mean()
    return data


def relative_strength_index(
    data: pd.DataFrame, window: int = 14, column: str = "Close"
) -> pd.DataFrame:
    """
    Calculate the Relative Strength Index (RSI) for a given column in the DataFrame.

    Parameters:
    data (pd.DataFrame): The input DataFrame containing stock data.
    window (int): The window size for the RSI calculation.
    column (str): The column name on which to calculate the RSI.

    Returns:
    pd.DataFrame: DataFrame with an additional column for the RSI.
    """
    data[f"RSI"] = ta.rsi(data[column], length=window)
    return data


def volume_moving_average(
    data: pd.DataFrame, window: int = 20, column: str = "Volume"
) -> pd.DataFrame:
    """
    Calculate the moving average for the volume column in the DataFrame.

    Parameters:
    data (pd.DataFrame): The input DataFrame containing stock data.
    window (int): The window size for the moving average.
    column (str): The column name on which to calculate the moving average.

    Returns:
    pd.DataFrame: DataFrame with an additional column for the volume moving average.
    """
    data[f"Volume_MA"] = data[column].rolling(window=window).mean()
    return data


def macd(
    data: pd.DataFrame,
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
    column: str = "Close",
) -> pd.DataFrame:
    """
    Calculate the Moving Average Convergence Divergence (MACD) for a given column in the DataFrame.

    Parameters:
    data (pd.DataFrame): The input DataFrame containing stock data.
    fast (int): The fast period for the MACD calculation.
    slow (int): The slow period for the MACD calculation.
    signal (int): The signal period for the MACD calculation.
    column (str): The column name on which to calculate the MACD.

    Returns:
    pd.DataFrame: DataFrame with additional columns for MACD, MACD Signal, and MACD Histogram.
    """
    macd_indicator = ta.macd(data[column], fast=fast, slow=slow, signal=signal)
    data["MACD"] = macd_indicator["MACD_12_26_9"]
    data["MACD_Signal"] = macd_indicator["MACDs_12_26_9"]
    data["MACD_Hist"] = macd_indicator["MACDh_12_26_9"]
    return data
