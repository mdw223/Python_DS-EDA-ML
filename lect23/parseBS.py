import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
response= requests.get(URL)

soup = BeautifulSoup(response.content, "html.parser")

results = soup.find(id="ResultsContainer")

print(results.prettify())

# specify HTML element
python_jobs = soup.find_all('div')


print(python_jobs)
print(len(python_jobs))
