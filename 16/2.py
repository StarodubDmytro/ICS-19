import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

f = open("keywords.txt", "r", encoding="utf-8")
keywords = f.readline().split()
f.close()


import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

f = open("keywords.txt", "r", encoding="utf-8")
keywords = f.read().split()
f.close()

f = open("web.txt", "r", encoding="utf-8")
websites = f.readlines()
f.close()

for i in range(len(websites)):
    websites[i] = websites[i].strip()

for i in range(len(keywords)):
    counts = []

    for url in websites:
        try:
            r = requests.get(url)
            soup = BeautifulSoup(r.text, "html.parser")
            text = soup.get_text().lower()

            count = text.count(keywords[i].lower())
            counts.append(count)

        except requests.exceptions.RequestException:
            counts.append(0)

    plt.bar(websites, counts)
    plt.title(keywords[i])
    plt.xlabel("Сайти")
    plt.ylabel("Кількість згадок")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(keywords[i] + ".png")
    plt.show()
