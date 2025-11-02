import requests

url = "https://books.toscrape.com/"
response = requests.get(url)

print(response.status_code)  
print(response.text)

page = response.text
titles = []

for line in page.split('\n'):
    if 'title="' in line and 'alt="' not in line:
        start = line.find('title="') + len('title="')
        end = line.find('"', start)
        title = line[start:end]
        titles.append(title)

for t in titles[:10]:
    print(t)
