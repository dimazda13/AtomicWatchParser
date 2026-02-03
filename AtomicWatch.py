import requests
from LxmlSoup import LxmlSoup

url = requests.get("https://time100.ru/").text
soup = LxmlSoup(url)
target = soup.find_all('ul', id='worldtime-list')

with open('AtomicWatch/time.txt', 'w', encoding='UTF-8') as file:
    for i in target:
        file.write(i.get_text())


