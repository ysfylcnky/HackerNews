import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"
response = requests.get(url)
html = response.text

soup = BeautifulSoup(html, 'html.parser')

counter = 0
for new in soup.select('span.titleline > a[href]'):
    counter += 1
    title = new.get_text(strip=True)
    link = new['href']
    print(f"{counter}-){title}\n{link}\n")
    if counter == 30:
        break







