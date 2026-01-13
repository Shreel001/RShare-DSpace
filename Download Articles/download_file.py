import requests
import json
import os
from pathlib import Path

# 1. Define the folder where PDFs will be saved
DOWNLOAD_FOLDER = "sample_data"

# 2. Ensure the download folder exists
Path(DOWNLOAD_FOLDER).mkdir(parents=True, exist_ok=True)
print(f"Ensured directory '{DOWNLOAD_FOLDER}' exists.")

# 3. Load the article details from the JSON file
try:
    with open(r"../Data Extraction/article_details.json", "r") as f:
        source_data = json.load(f)
except FileNotFoundError:
    print("Error: 'article_details.json' not found. Please ensure the file is in the same directory.")
    exit()
except json.JSONDecodeError:
    print("Error: Could not decode JSON from 'article_details.json'. Check file format.")
    exit()

# 4. Loop through the data and download files
for index, article in enumerate(source_data):
    files_info = article.get('files', {})

    for file_obj in files_info:
        # Check if 'download_link' exists in the files_info
        download_link = file_obj.get('download_url')
        filename = file_obj.get('name')

        if download_link:
            
            # Constructing the full path where the file will be saved
            file_path = Path(DOWNLOAD_FOLDER) / filename
            
            print(f"\nAttempting to download file {index + 1}:")
            print(f"  URL: {download_link}")
            
            try:
                response = requests.get(download_link, stream=True)
                
                response.raise_for_status()

                with open(file_path, 'wb') as pdf_file:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            pdf_file.write(chunk)
                
                print(f"Successfully saved as: {file_path}")

            except requests.exceptions.RequestException as e:
                print(f"Error downloading file {index + 1} from {download_link}: {e}")
                
        else:
            print(f"\nSkipping article {index + 1}: No 'download_link' found in 'files' object.")