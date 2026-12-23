
# requests
import requests
# url = "https://quotes.toscrape.com/"
# response = requests.get(url)

# print(response.status_code)  #200 means success
# print(response.text[:500])   #print first 500 characters 

# parse
from bs4 import BeautifulSoup

# html = """
# <html><body>
# <h1>Welcome</h1>
# <p> This is a test paragraph. </p>
# </body> </html>
# """

# soup = BeautifulSoup(html, "html.parser")

# print(soup.h1.text)  #output : welcome
# print(soup.p.text)  #output: this is a test paragraph

#  step 1: send request
# url = "https://quotes.toscrape.com/"
# response = requests.get(url)  # requests.get(url) fetch html page

# step 2: parse html
# soup = BeautifulSoup(response.text, "html.parser") #BeautifulSoup(response.text, "html.parser") parse the page


# step 3: Extract quotes and authors.
# quotes = soup.find_all("span", class_="text")  #find_all() locates all matching tags
# authors = soup.find_all("small", class_="author")

# step 4: Display results
# for quote, author in zip(quotes, authors):   #zip() pair authors with their quotes
#     print(f"{author.text} said: {quote.text}")

# scraping product titles and prices

# url = "https://books.toscrape.com/"
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")

# books = soup.find_all("article", class_="product_pod")

# for book in books:
#     title = book.h3.a["title"]
#     price = book.find("p", class_="price_color").text
#     print(f"{title} - {price}")

import csv
url = "https://quotes.toscrape.com/"
response  =requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")  
authors = soup.find_all("small", class_="author")

with open("quotes.csv", "w", newline="" , encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Aurthor"])
    for quote, author in zip(quotes, authors):
        writer.writerow([quote.text, author.text])

print("Quotes saved to quotes.csv")
