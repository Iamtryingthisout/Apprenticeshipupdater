import requests
from bs4 import BeautifulSoup
url = "https://www.findapprenticeship.service.gov.uk/apprenticeships"
params={
    "sort" : "DistanceAsc",
    "searchterm" : "",
    "location" : "Dukinfield Stalybridge, Greater Manchester",
    "distance": "10",
    "apprenticeshipTypes": "Standard",
    "levelIds": ["5", "6"]
}


response = requests.get(url, params=params, headers={"User-Agent": "Mozilla/5.0"})
print(response.status_code)
soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.get_text(strip=True))