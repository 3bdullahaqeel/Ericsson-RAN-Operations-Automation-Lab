import pandas as pd



import logging

logging.basicConfig(
    filename="logs/automation.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logging.info("RAN Automation started")


try:
    df = pd.read_csv(
        "reports/parsed_alarms.csv",
        usecols=["Site", "Severity", "Alarm"],
        dtype=str
    )

    logging.info("AMOS data loaded successfully")

except FileNotFoundError:
    logging.error("AMOS data file not found")
    print("Error: AMOS data file not found")
    raise SystemExit(1)

except Exception as e:
    logging.exception(f"Unexpected error: {e}")
    print(f"Error: {e}")
    raise SystemExit(1)

df = df.apply(lambda col: col.str.strip())

print(df)


critical_alarms = df[df["Severity"] == "CRITICAL"]

print("\nCritical Alarms:")

print(critical_alarms)

print("Total Critical Alarms:", len(critical_alarms))


alarm_summary = df["Severity"].value_counts()

print("\nAlarm Summary:")

print(alarm_summary)

print("\nTotal Alarms:", len(df))


with pd.ExcelWriter(
    "reports/alarm_report.xlsx",
    engine="openpyxl"
) as writer:

    df.to_excel(writer, sheet_name="All Alarms", index=False)

    critical_alarms.to_excel(
        writer, sheet_name="Critical Alarms", index=False
    )

    alarm_summary.to_excel(writer, sheet_name="Alarm Summary")

print("\nExcel report generated successfully.")


logging.info(f"Total alarms detected: {len(df)}")

logging.info(
    f"Critical alarms detected: {len(critical_alarms)}"
)

logging.info("Excel report generated successfully")

logging.info("RAN Automation completed")


site_alarms = df.groupby("Site")["Alarm"].apply(list)

print("\nSite Alarm Correlation:")

print(site_alarms)


print("\nRoot Cause Analysis:")

rca_results = []

for site, alarms in site_alarms.items():

    if "Cell Down" in alarms and "Optical Link Failure" in alarms:
        root_cause = "Possible Fronthaul Failure"
        action = "Check fiber, SFP, and optical power levels"

    elif "Cell Down" in alarms and "SCTP Link Failure" in alarms:
        root_cause = "Possible SCTP or Transport Issue"
        action = "Check IP connectivity and SCTP association"

    elif "Radio Unit Failure" in alarms:
        root_cause = "Possible Radio Unit Fault"
        action = "Check RU alarms, power, and connectivity"

    else:
        root_cause = "Further Investigation Required"
        action = "Review alarms, KPIs, and traces"

    rca_results.append({
        "Site": site,
        "Root Cause": root_cause,
        "Recommended Action": action
    })

rca_df = pd.DataFrame(rca_results)

print(rca_df.to_string(index=False))

rca_df.to_excel("reports/rca_report.xlsx", index=False)

logging.info("RCA report generated successfully")





