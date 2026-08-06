import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Python_(programming_language)"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Infobox table शोधा
table = soup.find("table", class_="infobox")

data = []

if table:
    rows = table.find_all("tr")

    for row in rows:
        header = row.find("th")
        value = row.find("td")

        if header and value:
            data.append({
                "Field": header.get_text(strip=True),
                "Value": value.get_text(" ", strip=True)
            })

df = pd.DataFrame(data)
print(df)

df.to_csv("python_infobox.csv", index=False, encoding="utf-8")

print("✅ Table data saved to python_infobox.csv")
