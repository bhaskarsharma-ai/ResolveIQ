import pandas as pd


def analyze_hotspots(df):

    if df.empty:
        return pd.DataFrame()

    required_columns = [
        "District",
        "Locality",
        "Department",
        "Repeat_Flag"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing column: {column}"
            )

    hotspots = (
        df.groupby(
            ["District", "Locality", "Department"]
        )
        .agg(
            Complaint_Count=("Repeat_Flag", "size"),
            Repeat_Complaints=("Repeat_Flag", "sum")
        )
        .reset_index()
    )

    hotspots["Repeat_Percentage"] = (
        hotspots["Repeat_Complaints"]
        / hotspots["Complaint_Count"]
        * 100
    ).round(2)

    # Relative hotspot score
    hotspots["Hotspot_Score"] = (
        hotspots["Complaint_Count"] * 0.7
        + hotspots["Repeat_Percentage"] * 0.3
    ).round(2)

    # Relative ranking
    hotspots["Score_Percentile"] = (
        hotspots["Hotspot_Score"]
        .rank(pct=True, method="average")
    )

    def assign_severity(percentile):

        if percentile >= 0.80:
            return "High"

        elif percentile >= 0.50:
            return "Medium"

        return "Low"

    hotspots["Severity"] = (
        hotspots["Score_Percentile"]
        .apply(assign_severity)
    )

    hotspots = hotspots.sort_values(
        by="Hotspot_Score",
        ascending=False
    ).reset_index(drop=True)

    hotspots.insert(
        0,
        "Rank",
        range(1, len(hotspots) + 1)
    )

    return hotspots