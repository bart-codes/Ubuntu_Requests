import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def get_filename_from_url(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    if not filename or '.' not in filename:
        # Generate a filename if not present
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        filename = f'image_{timestamp}.jpg'
    return filename

def main():
    print("Welcome! In the spirit of Ubuntu, let's connect, share, and appreciate our global community.")
    url = input("Please enter the image URL: ").strip()
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        if 'image' not in response.headers.get('Content-Type', ''):
            print("The URL does not point to an image.")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        print(f"Image saved as {filepath}")
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch the image: {e}")

if __name__ == "__main__":
    main()