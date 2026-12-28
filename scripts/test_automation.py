

import pandas as pd

df = pd.read_csv("reports/parsed_alarms.csv")

rca = pd.read_excel("reports/rca_report.xlsx")

assert len(df) == 5, "Incorrect total alarm count"

assert df["Site"].nunique() == 5, "Incorrect site count"

assert len(df[df["Severity"] == "CRITICAL"]) == 2, \
    "Incorrect critical alarm count"

assert len(rca) == 5, "Incorrect RCA results"

print("PASS: Total alarm count")
print("PASS: Site count")
print("PASS: Critical alarm count")
print("PASS: RCA report validation")

print("\nAll tests passed successfully")
