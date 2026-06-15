# Network Scanner

A multi-threaded TCP port scanner built with Python.

## Overview

This project is a simple network scanner that detects open TCP ports on a target host. It was developed as part of my learning journey in network programming, socket communication, and cybersecurity fundamentals.

## Features

- TCP port scanning
- Multi-threaded scanning
- Open port detection
- Scan time statistics
- Support for domain names and IP addresses

## Technologies

- Python
- Socket
- Threading
- Queue

## Project Structure

```text
network-scanner
├── scanner.py
└── README.md
```

## Usage

Run:

```bash
python scanner.py
```

Input target:

```text
github.com
```

Example output:

```text
[OPEN] Port 80
[OPEN] Port 443

Scan Time: 2.31 seconds
```

## Learning Objectives

This project helped me understand:

- IP addresses and ports
- TCP communication
- Socket programming
- Multi-threading
- Basic network reconnaissance techniques

## Future Improvements

- Service detection
- Banner grabbing
- UDP scanning
- GUI interface
- Export scan reports
- Vulnerability scanning modules

## Author

GitHub: codebyyz

---

⚠️ This project is intended for educational and authorized testing purposes only.
