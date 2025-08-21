import requests
from bs4 import BeautifulSoup

def scrape_news():
    url = "https://www.bbc.com/news"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = soup.find_all("h3")
    print("📰 Latest News Headlines:")
    for i, h in enumerate(headlines[:5], 1):
        print(f"{i}. {h.text.strip()}")

scrape_news()