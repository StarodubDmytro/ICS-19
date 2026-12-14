import requests
from bs4 import BeautifulSoup
import json

f = open("countries.txt", "r", encoding="utf-8")
countries = f.readlines()
f.close()
for i in range(len(countries)):
    countries[i] = countries[i].strip()
f = open("web.txt", "r", encoding="utf-8")
urls = f.readlines()
f.close()
for i in range(len(urls)):
    urls[i] = urls[i].strip()

country_counts = {}

for country in countries:
    country_counts[country] = 0
for url in urls:
    try:
        r = requests.get(url)
        if r.status_code == 200:
            soup = BeautifulSoup(r.text, "html.parser")
            text = soup.get_text()
            for country in countries:
                count = text.lower().count(country.lower())
                country_counts[country] += count
    except requests.exceptions.RequestException:
        pass
top_countries = []
for i in range(3):
    max_country = ""
    max_count = -1
    for country in country_counts:
        if country_counts[country] > max_count:
            max_count = country_counts[country]
            max_country = country
    if max_country != "":
        top_countries.append({"country": max_country, "count": max_count})

        country_counts[max_country] = -1

f = open("result.json", "w", encoding="utf-8")
json.dump(top_countries, f, ensure_ascii=False, indent=4)
f.close()
