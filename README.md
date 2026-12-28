
# Ericsson RAN Operations & Automation Lab

## Overview

A Python-based RAN Back Office automation lab designed
to demonstrate network operations, remote data collection,
alarm analysis, rule-based root cause analysis (RCA),
configuration validation, and automated reporting.

The project uses synthetic Ericsson-style alarm data
and a local SSH environment on Ubuntu/WSL.

## Architecture

SSH Collector
    |
    v
Regex Parser
    |
    v
Pandas Data Processing
    |
    v
Alarm Correlation and RCA
    |
    v
Excel and CSV Reports

## Key Features

- SSH automation using Paramiko
- Remote alarm data collection
- Regex-based log parsing
- Alarm severity filtering and aggregation
- Rule-based alarm correlation and RCA
- Troubleshooting recommendations
- Automated Excel and CSV reporting
- Logging and exception handling
- Automated test cases
- Concurrent SSH data collection
- Configuration pre-check and post-check
- Approval-based rollback planning

## Technologies

- Python 3.12
- Pandas
- Paramiko
- OpenPyXL
- Regular Expressions
- Linux / Ubuntu / WSL
- OpenSSH
- ThreadPoolExecutor
- Git

## Installation

Python 3.12 and a local SSH server are required.

Use Ericsson-RAN-Automation as the local directory name,
because the current collector references this path.

```bash
cd ~/Ericsson-RAN-Automation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Local SSH Prerequisites

Configure an authorized local OpenSSH server with:

- Host: 127.0.0.1
- Port: 2222
- SSH key authentication
- Private key: ~/.ssh/ran_lab_ed25519
- Verified server host key in known_hosts

The SSH collectors use the current local username.

## Usage

Run the complete alarm automation pipeline:

```bash
python3 run_automation.py
```

Run automated tests:

```bash
python3 scripts/test_automation.py
```

Run parallel SSH collection:

```bash
python3 scripts/parallel_collector.py
```

Run configuration validation and rollback planning:

```bash
python3 scripts/config_validation.py
```

The configuration validation example intentionally
contains an unexpected change to demonstrate detection.

## Generated Reports

- alarm_report.xlsx
- rca_report.xlsx
- parsed_alarms.csv
- config_validation.xlsx
- rollback_plan.xlsx

## Telecom Applications

- RAN Back Office Operations
- Fault Management
- Network Surveillance
- Service Assurance
- Root Cause Analysis
- Configuration Management
- Change Management
- Network Automation

## Future Improvements

- KPI performance analysis
- REST API integration
- Automated AMOS command execution
- Alarm timestamp correlation
- Machine learning anomaly detection
- O-RAN intelligent automation
- Agentic AI for network troubleshooting

## Disclaimer

This is an independent educational project using synthetic
network data. It is not affiliated with Ericsson and does
not contain proprietary Ericsson software or customer data.

Live AMOS integration requires authorized access.
No actual network configuration changes are performed.

## Author

Abdullah Alharbi

Telecommunications Engineer | RAN | LTE/5G |
Network Automation | AI/ML | O-RAN
