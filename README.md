📘 Log Stats Analyzer

A Python-based log analysis tool that processes server log files, identifies log levels, and generates structured summary reports.
Designed for debugging, monitoring, backend workflow analysis, and foundational systems engineering tasks.

🚀 Overview

The Log Stats Analyzer reads raw server logs and:

* 🔎 Detects ERROR, WARNING, and INFO entries

* 📊 Counts occurrences of each log level

* 📝 Generates a clean summary report (log_stats_report.txt)

* ⚡ Uses efficient line-by-line log processing

This project demonstrates file handling, text parsing, programmatic filtering, and automated reporting — valuable skills for backend engineers, DevOps roles, and system monitoring pipelines.

🧩 Features

| Feature                 | Description                                            |
| ----------------------- | ------------------------------------------------------ |
| 🔎 Log Detection        | Identifies key log levels (`ERROR`, `WARNING`, `INFO`) |
| 📊 Summary Generation   | Produces a structured statistical report               |
| ⚡ Efficient Processing  | Lightweight, fast log scanning                         |
| 📝 Clean Output         | Creates readable plain-text reports                    |
| 🧱 Extensible Structure | Easy to enhance for monitoring & analytics systems     |

📁 Project Structure

log-stats-analyzer/
│

├── main.py # Core script - processing and report generation

├── server_stats.log       # Input log dataset

├── log_stats_report.txt   # Auto-generated output report

└── README.md              # Documentation (this file)

⚙️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/sreeranga-chippala/log-stats-analyzer.git

cd log-stats-analyzer

2️⃣ Run the Program

python3 main.py

In Terminal : Report Saved Successfully. You can check the file.

A new file log_stats_report.txt will be created with the analyzed summary.

🧠 Sample Input

[2024-11-12 09:10:11] INFO Server started

[2024-11-12 09:12:45] WARNING High memory usage

[2024-11-12 09:13:22] ERROR Failed to connect to database

[2024-11-12 09:14:30] INFO Request processed

🧾 Sample Output

error_lines : 1

warning_lines : 1

info_lines : 2

total_lines : 4

🧰 Concepts Demonstrated

| Concept              | Description                                        |
| -------------------- | -------------------------------------------------- |
| 📄 File Handling     | Reading and parsing text log files                 |
| 🔎 Pattern Filtering | Detecting severity levels within log entries       |
| 🧩 Modular Logic     | Clear separation of reading, processing, reporting |
| ⚙️ Robust Execution  | Simple structure ensuring reliable summarization   |
| 📝 Report Formatting | Clean and consistent output design                 |

 💻 Technologies Used

* Python 3

* VS Code

* Git & GitHub

* Text/Log data parsing

* Modular scripting techniques

🌟 Future Enhancements

🔍 Add regex-based log pattern parsing

🧾 Export summary to JSON or CSV

⚡ Stream processing for large log files

🛠 CLI arguments for custom file paths

📊 Dashboard integration for visualization

☁️ Deploy as a lightweight API (FastAPI / Flask)

👨‍💻 Author

Chippala Sree Ranganath

🎓 B.E. in Artificial Intelligence and Machine Learning – MSRIT

🏫 Trained under NxtWave CCBP 4.0 Technologies

🔗 GitHub: sreeranga-chippala























































