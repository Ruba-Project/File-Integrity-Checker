# 🔐 File Integrity Checker

A Python-based cybersecurity tool that monitors file integrity using SHA-256 cryptographic hashing.

## 📌 Project Overview

The File Integrity Checker detects unauthorized changes to files by calculating SHA-256 hashes and comparing them against a previously stored baseline.

It helps identify modified, newly created, and deleted files.

## 🚀 Features

- SHA-256 cryptographic hashing
- Baseline initialization and JSON storage
- File modification detection
- New file detection
- Deleted file detection
- Baseline update functionality
- Linux file permission protection

## 🛠️ Technologies Used

- Python 3
- SHA-256
- JSON
- Linux / Kali Linux
- Git and GitHub

## 📂 Project Structure

```text
File-Integrity-Checker/
├── integrity.py
├── logs/
├── secure/
│   └── baseline.json
├── README.md
└── .gitignore
```

## ⚙️ Installation

```bash
git clone https://github.com/Ruba-Project/File-Integrity-Checker.git
cd File-Integrity-Checker
```

## 💻 Usage

Initialize baseline:

```bash
python3 integrity.py init logs
```

Check file integrity:

```bash
python3 integrity.py check logs
```

Update baseline:

```bash
python3 integrity.py update logs/auth.log
```

## 🔍 Detection Results

| Status | Description |
|---|---|
| UNMODIFIED | File remains unchanged |
| MODIFIED | File content has changed |
| NEW FILE | A new file is detected |
| DELETED | A previously tracked file is missing |

## 🔒 Security

The project uses SHA-256 hashing to detect file changes. Linux file permissions restrict ordinary local-user access to the baseline.

For stronger protection, production deployments should store the baseline separately or use a digitally authenticated remote baseline.

## 👩‍💻 Author

**Ruba Rajavel**

B.Tech – Information Technology  
Cybersecurity Enthusiast

GitHub: https://github.com/Ruba-Project
## Roadmap.sh Project

Project URL: https://roadmap.sh/projects/file-integrity-checker

GitHub Repository: https://github.com/Ruba-Project/File-Integrity-Checker
