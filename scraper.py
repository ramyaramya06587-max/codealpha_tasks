
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/"
current_url = base_url

books = []

session = requests.Session()

while current_url:

    response = session.get(current_url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select("article.product_pod"):

        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        availability = book.select_one(".availability").text.strip()
        rating = book.select_one("p.star-rating")["class"][1]
        product_url = urljoin(current_url, book.h3.a["href"])

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Product URL": product_url
        })

    next_page = soup.select_one("li.next a")

    if next_page:
        current_url = urljoin(current_url, next_page["href"])
    else:
        current_url = None

df = pd.DataFrame(books)

output_folder = Path(__file__).resolve().parent / "data"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "scraped_data.csv"
df.to_csv(output_file, index=False)

print("\nScraping completed successfully!")
print("Total books collected:", len(df))
print("Total columns:", len(df.columns))
print("CSV saved at:", output_file)
print("\nFirst 5 records:")
print(df.head())
