# 🔐 Smart Security System — AI Facial Recognition & Intrusion Detection (PFE)

Containerized **Smart Surveillance & Access Control System** (Final Year Project / PFE at **ESTE**) combining real-time facial recognition in Python (`OpenCV` + `dlib` / `face_recognition`), instant **Telegram intruder alerts**, a **MySQL** event log database, and a **PHP + Bootstrap** monitoring dashboard — all orchestrated with **Docker Compose**.

---

## ✨ Key Features

- **Real-Time Facial Recognition (`python_core/main.py`):** Connects to an IP camera stream (`OpenCV`), detects faces, and matches encodings against authorized faces in `storage/authorized/` using `face_recognition`.
- **Confirmation Delay & Anti-Spam Lock:** Multi-frame verification window (`DETECTION_DELAY`) to reduce false positives, followed by session locking until the person leaves the frame.
- **Anti-Spoofing Head-Pose Check (`python_core/anti_spoof.py`):** Estimates head orientation (`LEFT`, `RIGHT`, `CENTER`) from facial landmarks.
- **Instant Telegram Alerts (`python_core/notifications.py`):** Captures intruder snapshots to `storage/intruders/` and dispatches photo alerts to configured Telegram administrator Chat IDs.
- **Web Monitoring Dashboard (`dashboard/`):**
  - Live statistics (total alerts, today's alerts, 7-day breakdown, latest capture preview, and system status).
  - Full detection history (`history.php`) with captured snapshots and timestamps.
  - Authorized member registration (`add_user.php`) with photo upload.
- **Containerized Architecture (`docker-compose.yml`):** Isolated services for **MySQL 5.7**, **PHP 7.4 + Apache Dashboard**, **Python AI Core**, and **phpMyAdmin**.

---

## 🛠️ Tech Stack

- **AI & Computer Vision:** `Python 3.9`, `OpenCV`, `face_recognition`, `dlib`, `NumPy`
- **Web Dashboard:** `PHP 7.4`, `PDO`, `Bootstrap 5`, `HTML5`, `CSS3`
- **Database:** `MySQL 5.7`, `phpMyAdmin`
- **Alerts:** `Telegram Bot API` (`requests`)
- **DevOps:** `Docker`, `Docker Compose`

---

## 📁 Project Structure

```text
smart-security-system/
├── docker-compose.yml         # Multi-container orchestration (db, web-dashboard, python-app, phpmyadmin)
├── init.sql                   # MySQL schema (logs & system_state tables)
├── .env.example               # Example environment variables for Telegram alerts
├── python_core/
│   ├── Dockerfile             # Python 3.9 + OpenCV/dlib container
│   ├── main.py                # Camera stream loop, face matching, logging & alert trigger
│   ├── simple_facerec.py      # Face encoding & detection helper
│   ├── anti_spoof.py          # Facial landmark head-pose verification
│   ├── notifications.py       # Telegram photo alert sender
│   ├── database.py            # MySQL connector helpers
│   └── requirements.txt
├── dashboard/
│   ├── Dockerfile             # PHP 7.4 Apache + mysqli/pdo_mysql container
│   ├── index.php              # Monitoring overview & weekly alert stats
│   ├── history.php            # Chronological log of authorized & intruder detections
│   ├── add_user.php           # Add authorized/known profiles with photo upload
│   ├── db_conn.php            # PDO MySQL connection
│   └── assets/css/            # Dashboard stylesheets
└── storage/
    ├── authorized/            # Reference photos of authorized people
    └── intruders/             # Captured snapshots of unrecognized visitors
```

---

## 🚀 Getting Started (Docker Compose)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/bout-m/smart-security-system.git
   cd smart-security-system
   ```

2. **Configure environment variables:**
   Copy `.env.example` to `.env` and set your Telegram Bot Token and Admin Chat IDs:
   ```bash
   cp .env.example .env
   ```
   *(You can also pass `TELEGRAM_TOKEN` and `TELEGRAM_CHAT_IDS` under `python-app` in `docker-compose.yml`, and set `CAMERA_URL` in `python_core/main.py` to your IP camera or webcam stream.)*

3. **Add authorized reference faces:**
   Place clear portrait photos (e.g., `Firstname.jpg`) inside `storage/authorized/` or upload them via the dashboard (`add_user.php`).

4. **Launch all services:**
   ```bash
   docker-compose up --build
   ```

5. **Access the interfaces:**
   - **Web Dashboard:** `http://localhost`
   - **phpMyAdmin:** `http://localhost:8081`
