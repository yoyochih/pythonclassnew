from bs4 import BeautifulSoup

html = '''
<html><body>
    <h1>Yahoo 台股</h1>
    <a href="https://example.com/news/1">新聞一</a>
</body></html>
'''
soup = BeautifulSoup(html, "html.parser")
title = soup.find("h1").get_text(strip=True)
first_link = soup.find("a")["href"]

print("標題:", title)
print("第一個連結:", first_link)