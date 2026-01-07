Industrial Log Analyzer & Reporter
Project Overview
This project is an automated diagnostic tool developed to handle unstructured machine data from industrial systems. It parses raw log files to identify critical hardware events and generates professional, high-fidelity PDF health reports for maintenance teams.



Tech Stack
Python: Core logic and automation.


Regex (Regular Expressions): Advanced pattern matching for parsing timestamps and error levels.

Pandas: Data structuring and statistical aggregation of system logs.


ReportLab: Programmatic generation of PDF documents.

Key Features

Automated Data Extraction: Scans raw .log files for specific patterns including INFO, WARNING, and ERROR.


Diagnostic Analytics: Calculates the frequency of system failures to provide a high-level health summary.

Critical Event Detection: Specifically engineered to flag high-risk events such as:


Thermal Overheat: Detects specific temperature thresholds (e.g., 98.9C).


Emergency Shutdowns: Captures protocol initiations.


Database Timeouts: Identifies data persistence failures during recovery.

Project Structure
analyzer.py: The main execution script containing the parsing and PDF generation logic.

logs/: Directory for input log files (e.g., system_test.log).

requirements.txt: List of dependencies needed to run the project.

.gitignore: Configured to keep the repository clean by ignoring temporary files and local reports.

How to Run
Clone the repository:

Bash

git clone https://github.com/Midunmuthuraj/Indutrial-Log-Analyzer.git
Install Dependencies:

Bash

pip install -r requirements.txt
Execute the Analyzer:

Bash

python analyzer.py
View the Result: The generated report will be saved in the reports/ folder as System_Health_Report.pdf.
