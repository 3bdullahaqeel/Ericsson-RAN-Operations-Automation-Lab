import subprocess
import sys

scripts = [
    "scripts/ssh_collector.py",
    "scripts/regex_parser.py",
    "main.py"
]

for script in scripts:

    print(f"\nRunning: {script}", flush=True)

    subprocess.run(
        [sys.executable, script],
        check=True
    )

print("\nRAN Automation Pipeline Completed Successfully")

