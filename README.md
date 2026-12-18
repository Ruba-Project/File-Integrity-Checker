# File Integrity Checker

A Python-based cybersecurity tool that monitors file integrity
using SHA-256 hashing.

## Features

- SHA-256 file hashing
- Secure JSON baseline storage
- File modification detection
- New file detection
- Deleted file detection
- Baseline update functionality
- Linux file permission protection

## Technologies Used

- Python 3
- hashlib
- JSON
- Linux (Kali Linux)
- SHA-256

## Project Structure

File-Integrity-checker/
├── integrity.py
├── logs/
├── secure/
└── README.md

## Usage

### Initialize baseline

python3 integrity.py init logs

### Check file integrity

python3 integrity.py check logs

### Update baseline

python3 integrity.py update logs/auth.log

## Security

The project uses SHA-256 hashing to identify
unexpected file changes.

Baseline file permissions are restricted using
Linux chmod permissions.

## Author

Ruba Rajavel
B.Tech Information Technology
