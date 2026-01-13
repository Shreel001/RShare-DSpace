import requests

# Figshare OAuth2 token endpoint
token_url = "https://api.figshare.com/v2/token"

client_id = "#################################"
client_secret = "##############################"

data = {
    "grant_type": "client_credentials",
    "client_id": client_id,
    "client_secret": client_secret
}

try:
    # Request access token
    response = requests.post(token_url, data=data)
    response.raise_for_status()

    token_info = response.json()
    access_token = token_info.get("access_token")
    print("Access token received:", access_token)

except requests.exceptions.RequestException as e:
    print(f"Error: {e}")