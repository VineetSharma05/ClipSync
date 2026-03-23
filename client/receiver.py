import requests
import time
import os

SERVER = "http://10.30.201.178:5000/"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "inbox")

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

downloaded_files = set()


def get_files():
    try:
        res = requests.get(SERVER + "/files")
        return res.json().get("files", [])
    except:
        return []


def download_file(filename):
    try:
        url = SERVER + "/download/" + filename
        res = requests.get(url)

        if res.status_code != 200:
            print(f"[!] Failed to download {filename} (Status: {res.status_code})")
            return

        file_path = os.path.join(DOWNLOAD_FOLDER, filename)

        with open(file_path, "wb") as f:
            f.write(res.content)

        print(f"[↓] Downloaded: {filename}")

    except Exception as e:
        print("[!] Error:", e)


if __name__ == "__main__":
    print("📥 Receiver started...")

    while True:
        files = get_files()

        for file in files:
            if file not in downloaded_files:
                download_file(file)
                downloaded_files.add(file)

        time.sleep(3)
