import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
page = requests.get(URL)
soup = BeautifulSoup(page.content, "html.parser")
results = soup.find(id="ResultsContainer")
print(results.prettify())

job_elements = results.find_all("div", class_="card-content")

for job_element in job_elements:
    location_element = job_element.find("p", class_="location")
    print(location_element.text.strip())
    print()

