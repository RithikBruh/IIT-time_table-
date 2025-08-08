import requests

url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTiAdsIP4l6e7XYGzO3aD5n_22sK1ZvTocimU_ikrHRrVklwsVfovNQ3-KXpext75cfCKeYJhTl2r4w/pubhtml"  # Replace with the real website URL

headers = {
    "User-Agent": "Mozilla/5.0"  # Pretend to be a browser
}

response = requests.get(url, headers=headers)
html_content = response.text

# Save it locally
with open("page.html", "w", encoding="utf-8") as file:
    file.write(html_content)
