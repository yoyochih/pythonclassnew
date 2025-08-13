# write
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Hello Python\n這是測試檔案\n")

# read
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("讀到內容:\n", content)