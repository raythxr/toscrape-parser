import time
import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
import pandas as pd
url = "http://books.toscrape.com/"

with open('books.csv', mode='w', newline='', encoding='utf-8-sig') as file:
    writer = csv.writer(file, delimiter=';')
    writer.writerow(['Название', 'Цена', 'Рейтинг'])

    while True:
        response = requests.get(url)
        response.encoding = 'utf-8'

        html_content = response.text
        soup = BeautifulSoup(html_content, "html.parser")

        books = soup.find_all('article', class_='product_pod')

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            rate = book.p["class"][-1]
            writer.writerow([title, price, rate])

        next_btn = soup.find('li', class_='next')

        if next_btn is not None:
            btn = next_btn.a['href']
            url = urljoin(url, next_btn.a['href'])
            time.sleep(1)
        else:
            break

df = pd.read_csv(
    "books.csv",
    sep = ';',
    encoding = "utf-8-sig"
)
df["Цена"] = (
    df["Цена"]
    .str.replace('£', "")
    .astype(float)
)
df.to_excel(
    "books.xlsx",
    index = False
)