import requests
from bs4 import BeautifulSoup
import json

urls = []

while True:
    url = input("URL: ")

    if url == "":
        break

    urls.append(url)

results = []

for url in urls:
    try:
        r = requests.get(url)

        if r.status_code == 200:
            soup = BeautifulSoup(r.text, "html.parser")
            text = soup.get_text()

            count = text.lower().count("ukraine")

            results.append({
                "url": url,
                "Ukraine_count": count
            })

            print("Ukraine:", count)

    except requests.exceptions.RequestException:
        print("Помилка:", url)

f = open("news.json", "w", encoding="utf-8")
json.dump(results, f, ensure_ascii=False, indent=4)
f.close()
