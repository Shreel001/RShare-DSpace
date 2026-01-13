import requests
import json

# Access token
access_token = "#####################"

# Figshare API endpoint to get groups
url = "https://api.figshare.com/v2/account/institution/groups"

headers = {
    "Authorization": f"Bearer {access_token}",
    'Content-Type': 'application/json'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=2))  # Debug

    groups = []

    for item in data:
        groups.append({"id": item["id"]})

    with open("groups.json", "w", encoding="utf-8") as f:
        json.dump(groups, f, indent=4, ensure_ascii=False)
else:
    print(f"Failed to fetch groups: {response.status_code}")