Project Overview

A Python-based application designed to evaluate telecom network performance using key performance indicators (KPIs).

The program analyzes Call Success Rate (CSR), Drop Call Rate (DCR), and Network Availability to classify network health.

Features

Accepts user-defined KPI values.
Validates KPI inputs between 0% and 100%.
Classifies network health as Healthy, Warning, or Critical.
Identifies KPIs that fail defined thresholds.
Generates a network health report.
Technologies Used

Python
Decimal module
Conditional statements
Functions
Lists
Exception handling
KPI Classification Rules

Healthy

CSR ≥ 98%
DCR ≤ 1%
Availability ≥ 99%
Warning

CSR ≥ 95%
Availability ≥ 98%
Does not satisfy all Healthy conditions.
Critical

Does not satisfy Healthy or Warning conditions.
Example

Input:

Cell ID: CELL_002
CSR: 97.5%
DCR: 1.8%
Availability: 99.2%
Output:

Network Health: WARNING
Failed KPIs: 2
Failed KPI Names: CSR, DCR
How to Run

Install Python 3.
Download the network_health_monitor.py file.
Run the file using Python.
Enter the requested Cell ID and KPI values.
View the generated report.
Future Improvements

Support multiple cells.
Analyze KPI data from CSV files.
Generate summary reports.
Add visualizations.
Explore ML-based anomaly detection.
Disclaimer

This is a personal learning project using simplified KPI thresholds. It does not represent official operator-specific network performance standards.