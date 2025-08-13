import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt

def plot_stock():
    code = entry.get().strip()
    if not code:
        status.config(text="請輸入代碼")
        return
    # 用模擬資料示例
    dates = pd.date_range("2024-01-01", periods=10, freq="D")
    close = [600,602,605,603,610,612,615,617,616,620]
    df = pd.DataFrame({"date":dates,"close":close})
    plt.figure()
    plt.plot(df["date"], df["close"])
    plt.title(f"{code} Close (Mock)")
    plt.xlabel("Date"); plt.ylabel("Close")
    plt.xticks(rotation=45)
    plt.tight_layout()
    fname = f"{code}_close.png"
    plt.savefig(fname)
    status.config(text=f"已輸出圖檔：{fname}")

root = tk.Tk()
root.title("Stock Viewer")
root.geometry("360x160")

tk.Label(root, text="股票代碼：").pack()
entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="畫圖", command=plot_stock).pack(pady=5)
status = tk.Label(root, text="")
status.pack()

root.mainloop()