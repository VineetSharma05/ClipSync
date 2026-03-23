# ClipSync

ClipSync is a lightweight distributed file synchronization system that enables seamless file transfer between a Host machine and a Virtual Machine (VM).

It is designed as a workaround for broken clipboard/file sharing in virtualization environments like VirtualBox.

---

## Features

* Bidirectional file sync (Host ↔ VM)
* Event-driven uploads using Watchdog
* Automatic downloads using polling
* Works over local network (LAN)
* Supports all file types

---

## Architecture

```
VM (Client)  <------>  Host (Server)
```

### Server (Host Machine)

* Runs Flask server
* Manages two folders:

```
server/
├── storage/   → Files received from VM
├── outbox/    → Files to send to VM
```

---

### Client (VM or Any System)

* Contains:

  * `sender.py` → uploads files automatically
  * `receiver.py` → downloads files automatically

```
client/
├── sync_folder/ → Place files here to send
├── inbox/       → Received files appear here
```

---

## Setup Instructions

---

### 1.Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ClipSync.git
cd ClipSync
```

---

### 2.Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3.Run Server (Host)

```bash
cd server
python app.py
```

---

### 4️.Configure Client (VM)

* Open `sender.py` and `receiver.py`
* Update SERVER URL:

```python
SERVER = "http://YOUR_HOST_IP:5000"
```

---

### 5️.Run Client (VM)

```bash
cd client
python sender.py
python receiver.py
```

---

## How It Works

### Sending File (VM → Host)

1. Place file inside:

```
client/sync_folder/
```

2. File is automatically uploaded to:

```
server/storage/
```

---

### Sending File (Host → VM)

1. Place file inside:

```
server/outbox/
```

2. File is automatically downloaded to:

```
client/inbox/
```

---

## Notes

* Both systems must be on the same network
* Host IP may change when switching networks
* Update IP in client config accordingly

---

## Future Improvements

* Clipboard synchronization (copy-paste support)
* Real-time sync (WebSockets)
* GUI interface
* Folder structure preservation
* Secure transfer

---

## Author

Built by Vineet Sharma
