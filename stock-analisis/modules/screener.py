import pandas as pd


def check_uptrend(data: pd.DataFrame) -> bool:
    return data["Close"].iloc[-1] > data["MA_50"].iloc[-1]


def check_pullback(
    data: pd.DataFrame, low: float = 0.15, high: float = 0.05
) -> tuple[bool, float]:
    close = data["Close"].iloc[-1]
    ma20 = data["MA_20"].iloc[-1]
    pullback = (close - ma20) / ma20
    return low <= pullback <= high, pullback


def check_volume_spike(
    data: pd.DataFrame, threshold: float = 1.5
) -> tuple[bool, float]:
    avg_volume = data["Volume_MA"].iloc[-1]
    current_volume = data["Volume"].iloc[-1]
    return current_volume >= threshold * avg_volume, current_volume / avg_volume


def check_rsi(data: pd.DataFrame) -> tuple[bool, float]:
    rsi = data["RSI"].iloc[-1]
    return 40 <= rsi <= 60, rsi


def score_signals(
    uptrend: bool, pullback: bool, volume_spike: bool, rsi_ok: bool
) -> int:
    score = 0
    if uptrend:
        score += 3
    if pullback:
        score += 2
    if volume_spike:
        score += 2
    if rsi_ok:
        score += 1
    return score


def analyze_stock(df, symbol):
    # Checks
    uptrend = check_uptrend(df)
    pullback_ok, pullback_val = check_pullback(df)
    rsi_ok, rsi_val = check_rsi(df)
    volume_ok, volume_ratio = check_volume_spike(df)

    score = score_signals(uptrend, pullback_ok, volume_ok, rsi_ok)

    return {
        "symbol": symbol,
        "uptrend": uptrend,
        "pullback_ok": pullback_ok,
        "pullback_pct": round(pullback_val * 100, 2),
        "rsi_ok": rsi_ok,
        "rsi": round(rsi_val, 2),
        "volume_ok": volume_ok,
        "volume_ratio": round(volume_ratio, 2),
        "score": score,
    }


def screener(stock_data: dict):
    """
    stock_data = {
        "BBCA.JK": df,
        "TLKM.JK": df,
        ...
    }
    """

    results = []

    for symbol, df in stock_data.items():
        try:
            res = analyze_stock(df, symbol)
            results.append(res)
        except Exception as e:
            print(f"Error: {symbol}", e)

    df_result = pd.DataFrame(results)

    # Sorting by best score
    df_result = df_result.sort_values(by="score", ascending=False)

    return df_result
