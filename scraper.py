import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Eroare la accesare: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    produse = []

    for produs in soup.select("article.product_pod"):
        nume = produs.h3.a["title"]
        pret_raw = produs.select_one("p.price_color").text
        pret = pret_raw.replace("£", "")
        pret_curat = pret.encode('ascii', 'ignore').decode().strip()
        id_produs = produs.h3.a["href"]

        produse.append({
            "nume": nume,
            "pret": float(pret_curat),
            "pret_redus": float(pret_curat),
            "id": id_produs
        })

    if produse:
        df = pd.DataFrame(produse)
        df.to_csv("produse_books.csv", index=False)
        print("Datele au fost salvate în produse_books.csv")
    else:
        print(" Nu s-au găsit produse!")

# URL de test (categorie: science)
url = "https://books.toscrape.com/catalogue/category/books/science_22/index.html"
scrape_books(url)




