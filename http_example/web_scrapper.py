import requests
from bs4 import BeautifulSoup

url = 'https://www.realformstudio.com'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
"""Extract and print all linksfor link in soup.find_all('a'):  print(link.get('href'))"""