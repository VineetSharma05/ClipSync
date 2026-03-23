import time
import requests
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# 🔗 Change this if your host IP changes
SERVER = "http://10.30.201.178:5000/"

# 📁 Set base directory properly
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WATCH_FOLDER = os.path.join(BASE_DIR, "sync_folder")


class FileHandler(FileSystemEventHandler):

    def upload_file(self, file_path):
        try:
            with open(file_path, "rb") as f:
                files = {"file": f}
                response = requests.post(SERVER + "/upload", files=files)

            print(f"[✓] Uploaded: {file_path}")
            print("   Response:", response.json())

        except Exception as e:
            print("[!] Error uploading file:", e)

    def on_created(self, event):
        print("EVENT DETECTED:", event.src_path)

        if event.is_directory:
            print(f"[📁] Folder detected (ignored for now): {event.src_path}")
            return

        file_path = event.src_path
        print(f"[📄] New file detected: {file_path}")

        self.upload_file(file_path)


if __name__ == "__main__":
    os.makedirs(WATCH_FOLDER, exist_ok=True)

    print("👀 Watching folder:", WATCH_FOLDER)

    event_handler = FileHandler()
    observer = Observer()
    observer.schedule(event_handler, WATCH_FOLDER, recursive=False)

    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Stopping watcher...")
        observer.stop()

    observer.join()
