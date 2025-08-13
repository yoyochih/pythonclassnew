import pandas as pd
import matplotlib.pyplot as plt

# 模擬資料
dates = pd.date_range("2024-01-01", periods=10, freq="D")
close = [600,602,605,603,610,612,615,617,616,620]
df = pd.DataFrame({"date":dates,"close":close})
df.to_csv("tsmc_mock.csv", index=False)

# 讀取與繪圖
df = pd.read_csv("tsmc_mock.csv", parse_dates=["date"])
plt.figure()
plt.plot(df["date"], df["close"])
plt.title("TSMC Close (Mock)")
plt.xlabel("Date")
plt.ylabel("Close")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("tsmc_close.png")
print("Saved tsmc_close.png")