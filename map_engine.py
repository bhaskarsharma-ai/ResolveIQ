import pandas as pd


# Approximate city centers for demonstration only
DISTRICT_COORDINATES = {
    "Bhopal": (23.2599, 77.4126),
    "Indore": (22.7196, 75.8577),
    "Jabalpur": (23.1815, 79.9864),
    "Gwalior": (26.2183, 78.1828),
    "Ujjain": (23.1793, 75.7849),
    "Rewa": (24.5364, 81.2960),
    "Satna": (24.6000, 80.8322),
    "Shahdol": (23.3000, 81.3500)
}


def add_demo_coordinates(df):

    df = df.copy()

    df["Latitude"] = df["District"].map(
        lambda d: DISTRICT_COORDINATES.get(d, (None, None))[0]
    )

    df["Longitude"] = df["District"].map(
        lambda d: DISTRICT_COORDINATES.get(d, (None, None))[1]
    )

    # Small deterministic offsets for demo visualization
    ward_numbers = (
        df["Locality"]
        .str.extract(r"(\d+)")[0]
        .fillna("1")
        .astype(int)
    )

    df["Latitude"] = (
        df["Latitude"] + (ward_numbers % 5) * 0.005
    )

    df["Longitude"] = (
        df["Longitude"] + (ward_numbers % 7) * 0.005
    )

    return df