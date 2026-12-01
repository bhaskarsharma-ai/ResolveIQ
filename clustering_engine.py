import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import DBSCAN


def create_complaint_clusters(df, threshold=0.50):

    if df.empty:
        return pd.DataFrame()

    working_df = df.copy()
    working_df["cluster"] = -1

    group_columns = ["department", "district", "locality"]

    cluster_counter = 0

    for _, group in working_df.groupby(group_columns):

        if len(group) < 2:
            continue

        texts = group["complaint_text"].fillna("").astype(str)

        vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )

        matrix = vectorizer.fit_transform(texts)

        model = DBSCAN(
            eps=1 - threshold,
            min_samples=2,
            metric="cosine"
        )

        labels = model.fit_predict(matrix)

        for label in set(labels):

            if label == -1:
                continue

            mask = labels == label

            working_df.loc[
                group.index[mask],
                "cluster"
            ] = cluster_counter

            cluster_counter += 1

    clustered_df = working_df[
        working_df["cluster"] != -1
    ].copy()

    if clustered_df.empty:
        return pd.DataFrame()

    summary = clustered_df.groupby("cluster").agg(
        Department=("department", "first"),
        District=("district", "first"),
        Locality=("locality", "first"),
        Complaint_Count=("complaint_id", "count"),
        Sample_Complaint=("complaint_text", "first")
    ).reset_index(drop=True)

    summary = summary.sort_values(
        "Complaint_Count",
        ascending=False
    )

    return summary