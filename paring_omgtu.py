from bs4 import BeautifulSoup
import requests
def parse_page():
    url = 'https://www.omgtu.ru/'
    print()
    page = requests.get(url)
    print(page.status_code)
    soup = BeautifulSoup(page.text, 'html.parser')
    block = soup.find_all('h3', class_='news-card__title')
    with open('parsing_results.txt', 'w', encoding='utf-8') as file:
        for i in block:
            file.write(i.text.strip() + "\n")
parse_page()