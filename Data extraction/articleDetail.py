import requests
import json

# Access token
access_token = "##############"

# Figshare API endpoint to get groups
url = f"https://api.figshare.com/v2/account/institution/groups"

headers = {
    "Authorization": f"Bearer {access_token}",
    'Content-Type': 'application/json'
}

all_files = []

try:
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        print(data)
        for data in data:
            url = f"https://api.figshare.com/v2/articles/{data['id']}"
            print(url)
            all_files.append(requests.get(url,headers).json())
        with open("article_details.json", "w", encoding="utf-8") as f:
            json.dump(all_files, f, indent=4, ensure_ascii=False)
    elif response.status_code == 401:
        print("Unauthorized. Check your token.")
    else:
        print(f"Request failed with status code {response.status_code}")
        print(response.text)

except requests.exceptions.RequestException as e:
    print(f"Error: {e}")