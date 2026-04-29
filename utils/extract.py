import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime


BASE_URL = "https://fashion-studio.dicoding.dev/"


def scrape_page(page):
    try:
        url = f"{BASE_URL}page{page}" if page > 1 else BASE_URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        products = soup.find_all("div", class_="collection-card")

        data = []

        for product in products:
            try:
                # print(f"Scraping product {product}")
                title_tag = product.find("h3")
                price_tag = product.find("span", class_="price")
                details = product.find_all("p")
            
                title = title_tag.text.strip() if title_tag else None
                price = price_tag.text.strip() if price_tag else None

                rating = details[0].text.strip() if len(details) > 0 else None
                colors = details[1].text.strip() if len(details) > 1 else None
                size = details[2].text.strip() if len(details) > 2 else None
                gender = details[3].text.strip() if len(details) > 3 else None

                data.append(
                    {
                        "Title": title,
                        "Price": price,
                        "Rating": rating,
                        "Colors": colors,
                        "Size": size,
                        "Gender": gender,
                        "timestamp": datetime.now(),
                    }
                )

            except Exception as e:
                print("Skip one product:", e)

        return data

    except Exception as e:
        print(f"Error page {page}: {e}")
        return []


def scrape_all():
    all_data = []

    for page in range(1, 51):
        all_data.extend(scrape_page(page))
        # print(f"Scraped page {page}")

    return pd.DataFrame(all_data)
