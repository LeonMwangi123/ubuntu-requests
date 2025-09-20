import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("🌍 Ubuntu Image Fetcher: 'I am because we are' 🌍")
    
    # Prompt user for the image URL
    url = input("Enter the URL of the image you want to fetch: ").strip()
    
    # Create directory if not exists
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Fetch image from the internet
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # Try to extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If filename is missing, generate one
        if not filename:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        
        file_path = os.path.join(folder_name, filename)

        # Save image in binary mode
        with open(file_path, "wb") as file:
            file.write(response.content)
        
        print(f" Image successfully fetched and saved as: {file_path}")

    except requests.exceptions.MissingSchema:
        print(" Invalid URL. Please include 'http://' or 'https://'.")
    except requests.exceptions.ConnectionError:
        print(" Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print(" Request timed out. The server is taking too long to respond.")
    except requests.exceptions.HTTPError as e:
        print(f" HTTP error occurred: {e}")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
