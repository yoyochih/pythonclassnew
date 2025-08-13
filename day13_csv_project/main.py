import csv

# 讀入
with open("scores.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# 計算
for r in rows:
    total = int(r["math"]) + int(r["physics"]) + int(r["english"])
    r["total"] = total
    r["avg"] = round(total / 3, 2)

# 找最高分 (以 total)
top = max(rows, key=lambda x: x["total"])

# 寫出
with open("result.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name","math","physics","english","total","avg"])
    writer.writeheader()
    writer.writerows(rows)

print("最高分：", top["name"], top["total"])
print("已輸出 result.csv")