import pandas as pd


def analyze_root_causes(df):

    if df.empty:
        return pd.DataFrame()

    required_columns = [
        "department",
        "district",
        "locality",
        "complaint_text"
    ]

    if not all(col in df.columns for col in required_columns):
        return pd.DataFrame()

    data = df.copy()

    # Group complaints by service and locality
    grouped = data.groupby(
        ["department", "district", "locality"]
    )

    results = []

    for (department, district, locality), group in grouped:

        count = len(group)

        if count < 3:
            continue

        texts = " ".join(
            group["complaint_text"]
            .fillna("")
            .astype(str)
        ).lower()

        # Possible cause and preventive action
        if department == "Water Supply":

            cause = "Possible water supply disruption or pipeline issue"

            action = (
                "Inspect water pipelines, supply schedules "
                "and local distribution infrastructure."
            )

        elif department == "Sanitation":

            cause = "Possible recurring waste collection or cleaning issue"

            action = (
                "Review cleaning schedules, collection routes "
                "and service coverage."
            )

        elif department == "Roads":

            cause = "Possible recurring road maintenance issue"

            action = (
                "Inspect affected roads and review maintenance "
                "and repair schedules."
            )

        elif department == "Electricity":

            cause = "Possible recurring electricity service issue"

            action = (
                "Inspect local electrical infrastructure "
                "and review interruption records."
            )

        elif department == "Public Distribution":

            cause = "Possible recurring public distribution service issue"

            action = (
                "Review distribution schedules, stock records "
                "and delivery operations."
            )

        else:

            cause = "Recurring service issue requires investigation"

            action = (
                "Review local service records and "
                "investigate the recurring complaint pattern."
            )

        results.append({

            "Department": department,
            "District": district,
            "Locality": locality,
            "Complaint_Count": count,
            "Possible_Root_Cause": cause,
            "Evidence": f"{count} complaints recorded in this locality.",
            "Suggested_Preventive_Action": action,
            "Verification_Status": "Unverified hypothesis"

        })

    result_df = pd.DataFrame(results)

    if not result_df.empty:

        result_df = result_df.sort_values(
            "Complaint_Count",
            ascending=False
        )

    return result_df