
import requests
import pandas as pd
from datetime import datetime, timezone, timedelta

API_URL = "https://api.hyperliquid.xyz/info"
COIN = "BTC"
INTERVAL = "1m"


def get_candles():
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=24)

    payload = {
        "type": "candleSnapshot",
        "req": {
            "coin": COIN,
            "interval": INTERVAL,
            "startTime": int(start_time.timestamp() * 1000),
            "endTime": int(end_time.timestamp() * 1000)
        }
    }

    response = requests.post(
        API_URL,
        json=payload,
        timeout=30
    )
    response.raise_for_status()

    data = response.json()

    if not data:
        raise ValueError("沒有取得 BTC 歷史數據")

    df = pd.DataFrame(data)

    df["time"] = pd.to_datetime(
        df["t"], unit="ms", utc=True
    )

    for col in ["o", "h", "l", "c", "v"]:
        df[col] = pd.to_numeric(df[col])

    return df.sort_values("time").reset_index(drop=True)


def analyze(df):
    df["change"] = df["c"].diff()

    up_count = (df["change"] >= 100).sum()
    down_count = (df["change"] <= -100).sum()

    max_up = df["change"].max()
    max_down = df["change"].min()

    print("\n===== BTC 過去24小時分析 =====")
    print(f"數據數量：{len(df)} 根 1分鐘K線")
    print(f"最新價格：${df['c'].iloc[-1]:,.2f}")
    print(f"最大單分鐘收市升幅：${max_up:,.2f}")
    print(f"最大單分鐘收市跌幅：${max_down:,.2f}")
    print(f"單分鐘收市升至少 $100：{up_count} 次")
    print(f"單分鐘收市跌至少 $100：{down_count} 次")

    df.to_csv("btc_24h_data.csv", index=False)
    print("\n歷史數據已儲存為 btc_24h_data.csv")

    print(
        "\n注意：以上使用1分鐘K線收市價比較，"
        "不是任意連續60秒的精確逐筆成交分析。"
    )


if __name__ == "__main__":
    try:
        candles = get_candles()
        analyze(candles)
    except Exception as error:
        print(f"執行失敗：{error}")
