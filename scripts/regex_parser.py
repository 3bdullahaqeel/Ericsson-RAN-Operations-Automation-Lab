



import re
import pandas as pd

pattern = r"^(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2}:\d{2})\s+(RBS\d+)\s+(CRITICAL|MAJOR|MINOR|WARNING)\s+(.+)$"

records = []

with open("data/amos_remote.log", "r") as file:

    for line in file:

        match = re.search(pattern, line)

        if match:
            records.append(match.groups())

df = pd.DataFrame(
    records,
    columns=["Date", "Time", "Site", "Severity", "Alarm"]
)

print(df.to_string(index=False))

df.to_csv("reports/parsed_alarms.csv", index=False)

print("\nCSV report generated successfully.")


