# Mini Web Scraper - Proiect Big Data

Acest proiect constă în realizarea unui scraper simplu pentru extragerea de date dintr-un magazin online. A fost utilizat site-ul [Books to Scrape](https://books.toscrape.com) — o platformă creată special pentru exerciții de scraping, fără protecții anti-bot.

Scraperul preia:
- Titlul cărții
- Prețul
- ID-ul (link către pagină)
- Prețul redus (identic cu prețul, deoarece site-ul nu afișează discount-uri)

##  Tehnologii utilizate

- Python 3
- requests
- BeautifulSoup4
- pandas

##  Cum se rulează

1. Instalează dependențele:
   ```bash
   pip install -r requirements.txt

