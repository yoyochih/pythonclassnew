filename = "not_exists.txt"
try:
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print(f"找不到檔案：{filename}")