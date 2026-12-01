import pandas as pd


def detect_trends(df):

    if df.empty:
        return pd.DataFrame()

    data = df.copy()

    # Detect date column automatically
    possible_date_columns = [
        "date",
        "complaint_date",
        "created_at",
        "timestamp",
        "Date"
    ]

    date_column = None

    for column in possible_date_columns:
        if column in data.columns:
            date_column = column
            break

    if date_column is None:
        raise ValueError(
            f"No date column found. Available columns: "
            f"{data.columns.tolist()}"
        )

    # Convert selected column to datetime
    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    data = data.dropna(subset=[date_column])

    if data.empty:
        return pd.DataFrame()

    latest_date = data[date_column].max()

    current_start = latest_date - pd.Timedelta(days=30)
    previous_start = latest_date - pd.Timedelta(days=60)

    current_period = data[
        (data[date_column] > current_start) &
        (data[date_column] <= latest_date)
    ]

    previous_period = data[
        (data[date_column] > previous_start) &
        (data[date_column] <= current_start)
    ]

    group_columns = [
        "department",
        "district",
        "locality"
    ]

    current_counts = (
        current_period.groupby(group_columns)
        .size()
        .reset_index(name="Current_Count")
    )

    previous_counts = (
        previous_period.groupby(group_columns)
        .size()
        .reset_index(name="Previous_Count")
    )

    trends = current_counts.merge(
        previous_counts,
        on=group_columns,
        how="left"
    )

    trends["Previous_Count"] = (
        trends["Previous_Count"]
        .fillna(0)
        .astype(int)
    )

    trends["Increase"] = (
        trends["Current_Count"]
        - trends["Previous_Count"]
    )

    trends["Change_Percent"] = trends.apply(
        lambda row: (
            round(
                (
                    (row["Current_Count"] -
                     row["Previous_Count"])
                    / row["Previous_Count"]
                ) * 100,
                2
            )
            if row["Previous_Count"] > 0
            else None
        ),
        axis=1
    )

    trends = trends[
        trends["Increase"] > 0
    ].copy()

    trends = trends.sort_values(
        "Increase",
        ascending=False
    )

    trends = trends.rename(columns={
        "department": "Department",
        "district": "District",
        "locality": "Locality"
    })

    return trends