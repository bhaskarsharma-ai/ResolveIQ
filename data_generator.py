import pandas as pd
import numpy as np


def generate_data(n=1000):

    np.random.seed(42)

    departments = [
        "Water Supply",
        "Electricity",
        "Roads",
        "Sanitation",
        "Public Distribution"
    ]

    categories = {
        "Water Supply": ["Water shortage", "Pipeline leakage", "Water quality"],
        "Electricity": ["Power outage", "Transformer issue", "Voltage fluctuation"],
        "Roads": ["Road damage", "Potholes", "Road repair"],
        "Sanitation": ["Garbage collection", "Drainage", "Cleaning"],
        "Public Distribution": ["Ration shortage", "Ration card", "Distribution delay"]
    }

    districts = [
        "Bhopal", "Indore", "Jabalpur",
        "Gwalior", "Ujjain", "Rewa",
        "Satna", "Shahdol"
    ]

    complaint_texts = {
        "Water Supply": [
            "Water supply stopped in our locality",
            "Pipeline leakage on the street",
            "Water is not available for several days",
            "Low water pressure in our area"
        ],
        "Electricity": [
            "Electricity outage in our area",
            "Frequent power cuts",
            "Transformer not working properly",
            "Voltage fluctuations"
        ],
        "Roads": [
            "Road has potholes",
            "Road damaged after rainfall",
            "Road repair needed",
            "Damaged road causing inconvenience"
        ],
        "Sanitation": [
            "Garbage not collected",
            "Drain overflowing",
            "Waste accumulated on street",
            "Street cleaning not happening"
        ],
        "Public Distribution": [
            "Ration not distributed",
            "Ration shop not providing supplies",
            "Ration distribution delayed",
            "Issue with ration card"
        ]
    }

    rows = []

    for i in range(n):

        department = np.random.choice(departments)

        category = np.random.choice(categories[department])

        district = np.random.choice(districts)

        locality = f"Ward {np.random.randint(1, 21)}"

        complaint_text = np.random.choice(
            complaint_texts[department]
        )

        complaint_date = pd.Timestamp("2026-01-01") + pd.Timedelta(
            days=np.random.randint(0, 335)
        )

        reopened = np.random.choice(
            [0, 1], p=[0.82, 0.18]
        )

        repeat_flag = np.random.choice(
            [0, 1], p=[0.70, 0.30]
        )

        status = np.random.choice(
            ["Resolved", "Pending", "In Progress"],
            p=[0.65, 0.20, 0.15]
        )

        rows.append({
            "complaint_id": f"MP{10000 + i}",
            "complaint_text": complaint_text,
            "department": department,
            "category": category,
            "district": district,
            "locality": locality,
            "complaint_date": complaint_date,
            "status": status,
            "reopened": reopened,
            "repeat_flag": repeat_flag
        })

    df = pd.DataFrame(rows)

    # Standardized column aliases for dashboard
    df["Complaint_ID"] = df["complaint_id"]
    df["Complaint_Text"] = df["complaint_text"]
    df["Department"] = df["department"]
    df["Category"] = df["category"]
    df["District"] = df["district"]
    df["Locality"] = df["locality"]
    df["Date"] = df["complaint_date"]
    df["Status"] = df["status"]
    df["Reopened_Flag"] = df["reopened"]
    df["Repeat_Flag"] = df["repeat_flag"]

    return df