from bs4 import BeautifulSoup as BS
import requests
import csv

class Enter:
    def __init__(self,url,title):
        self.url = url
        self.title = title
    
    def parse(self):
        r = requests.get(self.url)
        soup = BS(r.content, 'html.parser')
        items = soup.find_all('div', class_='product vm-col vm-col-1')
        new_list = []
        for item in items:
            new_list.append({
                'title': item.find('span', class_='prouct_name').get_text(),
                'price': item.find('span', class_='price').get_text(),
                'article' :item.find('span', class_='sku').get_text()
            })
        return new_list
    
    def save_to_csv(self, data):
        with open(self.title + '.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['title', 'price', 'article'])
            writer.writeheader()
            for item in data:
                writer.writerow(item)


enter = Enter(url='https://enter.kg/web-kamery_bishkek', title='enterweb-kamery_bishkek')
data1 = enter.parse()
enter.save_to_csv(data = data1)