
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "btc_24h_data.csv"


def create_report():
    df = pd.read_csv(FILE_NAME)

    df["time"] = pd.to_datetime(df["time"])

    plt.figure(figsize=(14, 6))
    plt.plot(df["time"], df["c"], label="BTC Price")

    plt.title("Hyperliquid BTC Perpetual - Last 24 Hours")
    plt.xlabel("Time")
    plt.ylabel("BTC Price (USDC)")
    plt.grid(True)
    plt.legend()
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("btc_24h_chart.png")
    plt.show()

    print("圖表已儲存：btc_24h_chart.png")


if __name__ == "__main__":
    try:
        create_report()
    except FileNotFoundError:
        print("找不到 btc_24h_data.csv，請先執行 main.py")
    except Exception as error:
        print(f"製作圖表失敗：{error}")
