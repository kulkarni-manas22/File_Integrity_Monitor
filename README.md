# 🔒 File Integrity Monitor

A Python-based File Integrity Monitoring (FIM) tool that detects unauthorized file changes by comparing SHA-256 hashes against a trusted baseline. This project simulates a real-world security monitoring workflow used by SOC (Security Operations Center) analysts.

---

## 📌 Project Overview

This tool continuously monitors a specified directory and detects:

- ✅ Modified files
- ✅ Newly added files
- ✅ Deleted files
- ✅ Unchanged files

The tool generates both human-readable and machine-readable reports after every scan.

---

## ✨ Features

- SHA-256 file hashing
- Baseline creation
- Continuous monitoring
- Detects:
  - Modified files
  - New files
  - Deleted files
  - Unchanged files
- TXT report generation
- JSON report generation
- User-controlled baseline updates
- Automatic timestamp generation

---

## 🛠 Technologies Used

- Python 3
- hashlib
- json
- os
- datetime
- time

---

## 📂 Project Structure

```
File-Integrity-Monitor/
│
├── monitored_files/
│   ├── sample1.txt
│   ├── sample2.txt
│
├── reports/
│   ├── integrity_report.txt
│   └── integrity_report.json
│
├── baseline.json
├── file_integrity_monitor.py
├── README.md
└── .gitignore
```

---

## 🚀 How It Works

1. Calculate SHA-256 hashes for every file.
2. Create a baseline during the first execution.
3. Compare future scans against the baseline.
4. Detect file integrity changes.
5. Generate TXT and JSON reports.
6. Ask the user whether to update the baseline if changes are detected.

---

## 📄 Sample Report

### Scan Summary

- Total Files Scanned
- Unchanged Files
- Modified Files
- New Files
- Deleted Files

### Detailed Results

```
notes.txt      ---> Modified
image.png      ---> New File
config.ini     ---> Deleted File
report.pdf     ---> Unchanged
```

---

## 🎯 Skills Demonstrated

- File Integrity Monitoring (FIM)
- SHA-256 Hashing
- Python File Handling
- JSON Processing
- Cybersecurity Automation
- Security Reporting
- Continuous Monitoring
- Baseline Comparison

---

## 🧪 Test Cases Performed

- Baseline creation
- No changes detected
- File modified
- File added
- File deleted
- Baseline updated
- Baseline not updated

---

## 📚 What I Learned

- File hashing using SHA-256
- Integrity verification
- Security monitoring concepts
- Report generation
- JSON data handling
- Automation using loops
- Practical SOC workflows

---

## 🔮 Future Improvements

- Flask Dashboard
- Email Notifications
- Logging
- Configuration File Support
- Multiple Folder Monitoring
- Scheduled Scans
- GUI Interface

---

## 👨‍💻 Author

**Manas Kulkarni**

Cybersecurity | Python | SOC Analyst Journey