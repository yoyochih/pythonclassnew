def parse_float(s):
    try:
        return float(s)
    except ValueError:
        raise ValueError(f"無效數值: {s!r}")

if __name__ == "__main__":
    test = ["10.5", "abc", "3.14"]
    for t in test:
        try:
            print(t, "->", parse_float(t))
        except Exception as e:
            print("錯誤:", e)