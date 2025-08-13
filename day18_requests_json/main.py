import json

# 離線示例
sample_json = {
    "stock": "2330.TW",
    "prices": [
        {"date":"2025-01-01","close":600},
        {"date":"2025-01-02","close":603}
    ]
}
text = json.dumps(sample_json)
data = json.loads(text)

print("股票:", data["stock"])
for p in data["prices"]:
    print(p["date"], p["close"])