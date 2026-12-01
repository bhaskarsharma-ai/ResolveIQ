import pandas as pd


def generate_recommendations(df):

    if df.empty:
        return pd.DataFrame()

    required_columns = [
        "District",
        "Locality",
        "Department",
        "Repeat_Flag",
        "Complaint_ID"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing column: {column}"
            )

    grouped = (
        df.groupby(
            ["District", "Locality", "Department"]
        )
        .agg(
            Complaint_Count=("Complaint_ID", "count"),
            Repeat_Complaints=("Repeat_Flag", "sum")
        )
        .reset_index()
    )

    grouped["Repeat_Percentage"] = (
        grouped["Repeat_Complaints"]
        / grouped["Complaint_Count"]
        * 100
    ).round(2)

    def suggest_action(row):

        department = row["Department"]

        count = row["Complaint_Count"]

        repeats = row["Repeat_Complaints"]

        if repeats >= 3:

            if department == "Water Supply":
                return (
                    "Inspect recurring supply interruptions, "
                    "pipeline condition and pressure records."
                )

            elif department == "Electricity":
                return (
                    "Review outage records, feeder reliability "
                    "and recurring equipment issues."
                )

            elif department == "Roads":
                return (
                    "Inspect repeated damage locations and "
                    "review repair and drainage records."
                )

            elif department == "Sanitation":
                return (
                    "Review collection schedules, route coverage "
                    "and recurring waste accumulation."
                )

            elif department == "Public Distribution":
                return (
                    "Verify distribution records, stock availability "
                    "and repeated service issues."
                )

        elif count >= 3:

            return (
                "Review complaint records and conduct "
                "a local service verification."
            )

        else:

            return (
                "Monitor complaint pattern and collect "
                "additional evidence."
            )

    grouped["Suggested_Intervention"] = grouped.apply(
        suggest_action,
        axis=1
    )

    grouped["Evidence_Required"] = (
        "Complaint records and field verification"
    )

    grouped["Verification_Status"] = (
        "Unverified recommendation"
    )

    grouped = grouped.sort_values(
        by=["Repeat_Complaints", "Complaint_Count"],
        ascending=False
    ).reset_index(drop=True)

    grouped.insert(
        0,
        "Rank",
        range(1, len(grouped) + 1)
    )

    return grouped