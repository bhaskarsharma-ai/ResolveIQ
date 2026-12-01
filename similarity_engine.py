import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_similar_complaints(df, threshold=0.35):

    if df.empty or len(df) < 2:
        return pd.DataFrame()

    texts = df["complaint_text"].fillna("").astype(str)

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(texts)

    similarity_matrix = cosine_similarity(matrix)

    results = []

    for i in range(len(df)):
        for j in range(i + 1, len(df)):

            score = similarity_matrix[i, j]

            if score >= threshold:

                results.append({
                    "Complaint ID 1": df.iloc[i]["complaint_id"],
                    "Complaint ID 2": df.iloc[j]["complaint_id"],
                    "Complaint 1": df.iloc[i]["complaint_text"],
                    "Complaint 2": df.iloc[j]["complaint_text"],
                    "District": df.iloc[i]["district"],
                    "Locality": df.iloc[i]["locality"],
                    "Similarity": round(float(score), 3)
                })

    result_df = pd.DataFrame(results)

    if not result_df.empty:
        result_df = result_df.sort_values(
            "Similarity", ascending=False
        )

    return result_df