import pandas as pd

pre = pd.read_csv("data/pre_check.csv")
post = pd.read_csv("data/post_check.csv")

pre = pre.set_index("Site").sort_index()
post = post.set_index("Site").sort_index()

expected = pre.copy()

expected.loc["RBS002", "PCI"] = 102

if not expected.index.equals(post.index):
    print("FAIL: Site inventory mismatch")
    raise SystemExit(1)

differences = expected.compare(
    post,
    result_names=("Expected", "Actual")
)

if differences.empty:
    print("PASS: Configuration validation successful")

else:
    print("FAIL: Unexpected configuration changes detected")
    print(differences)

differences.to_excel("reports/config_validation.xlsx")


rollback_plan = []

for site in differences.index:

    for parameter in expected.columns:

        actual_value = post.loc[site, parameter]
        expected_value = expected.loc[site, parameter]

        if actual_value != expected_value:

            rollback_plan.append({
                "Site": site,
                "Parameter": parameter,
                "Current Value": actual_value,
                "Restore Value": expected_value,
                "Status": "Pending Approval"
            })

rollback_df = pd.DataFrame(
    rollback_plan,
    columns=[
        "Site",
        "Parameter",
        "Current Value",
        "Restore Value",
        "Status"
    ]
)

print("\nProposed Rollback Plan:")

print(rollback_df.to_string(index=False))

rollback_df.to_excel(
    "reports/rollback_plan.xlsx",
    index=False
)
