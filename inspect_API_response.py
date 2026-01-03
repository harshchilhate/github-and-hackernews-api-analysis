"""Utility script for inspecting API request/response behavior:
- status codes
- headers
- rate limits
Used only during development and debugging."""

import requests

#Make an API call and check the response
url = "https://api.github.com/search/repositories"
url += "?q=language:python+stars:>10000&sort=stars"

headers = {"Accept":"application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code : {r.status_code}")

#Convert the responses object to a dictionary.
response_dict = r.json()

for key, value in r.headers.items():
    if "rate" in key.lower():
        print(key, value)
