import requests
import pandas
import bs4

url = "https://books.toscrape.com/index.html"

response = requests.get(url, timeout=10)
response.raise_for_status()

soup = bs4.BeautifulSoup(response.text, "html.parser")

category_links = soup.select("ul.nav-list ul li a")

category_names = []

for link in category_links:
    category_name = link.get_text(strip = True)
    category_names.append(category_name)

categories = pandas.DataFrame({"Category:": category_names})

categories.to_csv("book_categories.csv", index=False)