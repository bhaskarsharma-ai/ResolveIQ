import streamlit as st
import pandas as pd
import plotly.express as px

from data_generator import generate_data
from similarity_engine import find_similar_complaints
from clustering_engine import create_complaint_clusters
from root_cause_engine import analyze_root_causes
from trend_engine import detect_trends
from hotspot_engine import analyze_hotspots
from map_engine import add_demo_coordinates
from recommendation_engine import generate_recommendations


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="ResolveIQ | Governance Intelligence",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #10243A;
}

[data-testid="stSidebar"] * {
    color: #E8F0FA !important;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #14263D;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E5EAF1;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0px 2px 8px rgba(15, 35, 60, 0.04);
}

div[data-testid="stMetricValue"] {
    color: #152C46;
}

div[data-testid="stMetricLabel"] {
    color: #62748A;
}

.stButton > button {
    border-radius: 10px;
    min-height: 42px;
    border: 1px solid #D7E0EA;
    font-weight: 600;
}

.stDownloadButton > button {
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
}

hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(120deg,#10243A,#23496B);
        padding:28px;
        border-radius:18px;
        margin-bottom:24px;
    ">
        <h1 style="color:white;margin-bottom:5px;">
            🏛️ ResolveIQ
        </h1>
        <p style="color:#D8E6F5;font-size:17px;">
            Grievance Intelligence & Preventive Governance
        </p>
        <p style="color:#B8CCE1;font-size:13px;">
            Detect recurring patterns. Investigate potential causes.
            Support preventive interventions.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# DATA
# =========================================================

df = generate_data(1000)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown("## ResolveIQ")
st.sidebar.caption("Governance Intelligence Platform")

st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")

districts = ["All"] + sorted(
    df["District"].dropna().unique().tolist()
)

departments = ["All"] + sorted(
    df["Department"].dropna().unique().tolist()
)

selected_district = st.sidebar.selectbox(
    "District",
    districts
)

selected_department = st.sidebar.selectbox(
    "Department",
    departments
)

filtered_df = df.copy()

if selected_district != "All":
    filtered_df = filtered_df[
        filtered_df["District"] == selected_district
    ]

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == selected_department
    ]

st.sidebar.divider()

st.sidebar.caption(
    "Prototype data: synthetic records"
)

st.sidebar.caption(
    "All analytical findings require verification."
)


# =========================================================
# KPI CALCULATIONS
# =========================================================

total = len(filtered_df)

repeat_count = filtered_df[
    filtered_df["Repeat_Flag"] == 1
].shape[0]

repeat_rate = (
    repeat_count / total * 100
    if total > 0
    else 0
)

reopened = filtered_df[
    filtered_df["Reopened_Flag"] == 1
].shape[0]

district_count = filtered_df[
    "District"
].nunique()

department_count = filtered_df[
    "Department"
].nunique()


# =========================================================
# NAVIGATION
# =========================================================

tab_overview, tab_intelligence, tab_hotspots, tab_actions, tab_records = st.tabs(
    [
        "📊 Overview",
        "🧠 Intelligence Lab",
        "🔥 Hotspots",
        "🛡️ Action Center",
        "📋 Data Explorer"
    ]
)


# =========================================================
# TAB 1 - OVERVIEW
# =========================================================

with tab_overview:

    st.subheader("Executive Overview")

    st.caption(
        "A high-level view of grievance patterns "
        "across the selected filters."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Complaints",
        f"{total:,}"
    )

    col2.metric(
        "Repeat Complaints",
        f"{repeat_count:,}"
    )

    col3.metric(
        "Repeat Rate",
        f"{repeat_rate:.1f}%"
    )

    col4.metric(
        "Reopened Complaints",
        f"{reopened:,}"
    )

    st.divider()

    # -----------------------------------------
    # QUICK INSIGHTS
    # -----------------------------------------

    st.subheader("📌 Snapshot")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Districts",
        district_count
    )

    c2.metric(
        "Departments",
        department_count
    )

    c3.metric(
        "Records Analyzed",
        f"{total:,}"
    )

    st.divider()

    # -----------------------------------------
    # DEPARTMENT CHART
    # -----------------------------------------

    left, right = st.columns(
        [1.5, 1]
    )

    with left:

        st.subheader("Complaints by Department")

        department_counts = (
            filtered_df["Department"]
            .value_counts()
            .reset_index()
        )

        department_counts.columns = [
            "Department",
            "Count"
        ]

        fig_department = px.bar(
            department_counts,
            x="Department",
            y="Count",
            text="Count",
            color="Department",
            title=None
        )

        fig_department.update_layout(
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            margin=dict(
                l=10,
                r=10,
                t=20,
                b=20
            )
        )

        st.plotly_chart(
            fig_department,
            use_container_width=True
        )

    with right:

        st.subheader("Complaint Status")

        status_counts = (
            filtered_df["Status"]
            .value_counts()
            .reset_index()
        )

        status_counts.columns = [
            "Status",
            "Count"
        ]

        fig_status = px.pie(
            status_counts,
            names="Status",
            values="Count",
            hole=0.55
        )

        fig_status.update_layout(
            paper_bgcolor="white",
            margin=dict(
                l=10,
                r=10,
                t=20,
                b=20
            )
        )

        st.plotly_chart(
            fig_status,
            use_container_width=True
        )

    st.divider()

    # -----------------------------------------
    # DISTRICT CHART
    # -----------------------------------------

    st.subheader("District Complaint Distribution")

    district_counts = (
        filtered_df["District"]
        .value_counts()
        .reset_index()
    )

    district_counts.columns = [
        "District",
        "Count"
    ]

    fig_district = px.bar(
        district_counts,
        x="District",
        y="Count",
        color="Count"
    )

    fig_district.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    st.plotly_chart(
        fig_district,
        use_container_width=True
    )

    # -----------------------------------------
    # AUTOMATED SNAPSHOT
    # -----------------------------------------

    st.divider()

    st.subheader("📈 Analytical Snapshot")

    if total > 0:

        st.info(
            f"The selected dataset contains {total:,} complaints. "
            f"{repeat_count:,} records are marked as repeat complaints, "
            f"representing {repeat_rate:.2f}% of the selected records. "
            "This is a descriptive snapshot, not a verified assessment "
            "of service performance."
        )

    else:

        st.warning(
            "No complaint records available for selected filters."
        )


# =========================================================
# TAB 2 - INTELLIGENCE LAB
# =========================================================

with tab_intelligence:

    st.subheader("🧠 Complaint Intelligence")

    st.caption(
        "Explore similarity, complaint clusters, "
        "potential root causes and trends."
    )

    # -----------------------------------------
    # SIMILARITY
    # -----------------------------------------

    st.markdown("### 🔍 Similarity Detection")

    similarity_threshold = st.slider(
        "Similarity Threshold",
        0.10,
        1.00,
        0.35,
        0.05,
        key="new_similarity"
    )

    if st.button(
        "Run Similarity Detection",
        key="similarity_run"
    ):

        similar = find_similar_complaints(
            filtered_df,
            threshold=similarity_threshold
        )

        if similar.empty:

            st.warning(
                "No similar complaint pairs detected."
            )

        else:

            st.success(
                f"{len(similar)} result rows returned."
            )

            st.dataframe(
                similar,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Similarity Report",
                similar.to_csv(
                    index=False
                ).encode("utf-8"),
                "similarity_report.csv",
                "text/csv",
                key="download_similarity"
            )

    st.divider()

    # -----------------------------------------
    # CLUSTERING
    # -----------------------------------------

    st.markdown("### 🧩 Complaint Clustering")

    cluster_threshold = st.slider(
        "Clustering Threshold",
        0.10,
        1.00,
        0.35,
        0.05,
        key="new_cluster"
    )

    if st.button(
        "Run Clustering",
        key="cluster_run"
    ):

        clusters = create_complaint_clusters(
            filtered_df,
            cluster_threshold
        )

        if clusters.empty:

            st.warning(
                "No clusters generated."
            )

        else:

            st.dataframe(
                clusters,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Cluster Report",
                clusters.to_csv(
                    index=False
                ).encode("utf-8"),
                "cluster_report.csv",
                "text/csv",
                key="download_cluster"
            )

    st.divider()

    # -----------------------------------------
    # ROOT CAUSE ANALYSIS
    # -----------------------------------------

    st.markdown("### 🔬 Potential Root Cause Analysis")

    if st.button(
        "Run Root Cause Analysis",
        key="root_run"
    ):

        causes = analyze_root_causes(
            filtered_df
        )

        if causes.empty:

            st.warning(
                "No potential patterns found."
            )

        else:

            st.dataframe(
                causes,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Root Cause Report",
                causes.to_csv(
                    index=False
                ).encode("utf-8"),
                "root_cause_report.csv",
                "text/csv",
                key="download_root"
            )

            st.warning(
                "These are potential explanations based on patterns. "
                "They are not verified causal findings."
            )

    st.divider()

    # -----------------------------------------
    # TREND ANALYSIS
    # -----------------------------------------

    st.markdown("### 📈 Trend Analysis")

    if st.button(
        "Run Trend Analysis",
        key="trend_run"
    ):

        trends = detect_trends(
            filtered_df
        )

        if trends.empty:

            st.warning(
                "No trends detected."
            )

        else:

            st.dataframe(
                trends,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Trend Report",
                trends.to_csv(
                    index=False
                ).encode("utf-8"),
                "trend_report.csv",
                "text/csv",
                key="download_trend"
            )


# =========================================================
# TAB 3 - HOTSPOTS
# =========================================================

with tab_hotspots:

    st.subheader("🔥 Hotspot Intelligence")

    st.caption(
        "Identify relatively concentrated complaint patterns "
        "across locality, district and department."
    )

    if st.button(
        "Analyze Hotspots",
        key="hotspot_run"
    ):

        hotspots = analyze_hotspots(
            filtered_df
        )

        if hotspots.empty:

            st.warning(
                "No hotspot results available."
            )

        else:

            st.markdown(
                "### Hotspot Ranking"
            )

            st.dataframe(
                hotspots,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Hotspot Report",
                hotspots.to_csv(
                    index=False
                ).encode("utf-8"),
                "hotspot_report.csv",
                "text/csv",
                key="download_hotspot"
            )

            # ---------------------------------
            # SCORE CHART
            # ---------------------------------

            st.markdown(
                "### Hotspot Score Comparison"
            )

            if "Hotspot_Score" in hotspots.columns:

                chart_df = hotspots.head(20)

                fig_hotspots = px.bar(
                    chart_df,
                    x="Locality",
                    y="Hotspot_Score",
                    color="Severity",
                    hover_data=[
                        "District",
                        "Department",
                        "Complaint_Count",
                        "Repeat_Percentage"
                    ]
                )

                fig_hotspots.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white"
                )

                st.plotly_chart(
                    fig_hotspots,
                    use_container_width=True
                )

            # ---------------------------------
            # MAP
            # ---------------------------------

            st.markdown(
                "### 🗺️ Geographic Hotspots"
            )

            map_df = add_demo_coordinates(
                hotspots.head(50)
            )

            fig_map = px.scatter_map(
                map_df,
                lat="Latitude",
                lon="Longitude",
                size="Complaint_Count",
                color="Severity",
                hover_name="Locality",
                hover_data=[
                    "District",
                    "Department",
                    "Complaint_Count",
                    "Repeat_Percentage",
                    "Hotspot_Score"
                ],
                zoom=4,
                map_style="open-street-map"
            )

            st.plotly_chart(
                fig_map,
                use_container_width=True
            )

            st.warning(
                "Locations use approximate demo coordinates. "
                "They do not represent verified complaint locations."
            )


# =========================================================
# TAB 4 - ACTION CENTER
# =========================================================

with tab_actions:

    st.subheader("🛡️ Preventive Action Center")

    st.caption(
        "Rule-based interventions for patterns "
        "requiring further investigation."
    )

    st.markdown(
        """
        This module prioritizes recurring patterns and suggests
        potential preventive actions. Officers must verify
        evidence before acting.
        """
    )

    if st.button(
        "Generate Preventive Recommendations",
        key="recommendation_run"
    ):

        recommendations = generate_recommendations(
            filtered_df
        )

        if recommendations.empty:

            st.warning(
                "No recommendations available."
            )

        else:

            # ---------------------------------
            # RECOMMENDATION SUMMARY
            # ---------------------------------

            st.metric(
                "Patterns Reviewed",
                len(recommendations)
            )

            st.markdown(
                "### Recommended Interventions"
            )

            st.dataframe(
                recommendations,
                use_container_width=True,
                hide_index=True
            )

            # ---------------------------------
            # DOWNLOAD
            # ---------------------------------

            st.download_button(
                "Download Recommendations",
                recommendations.to_csv(
                    index=False
                ).encode("utf-8"),
                "preventive_recommendations.csv",
                "text/csv",
                key="download_recommendations"
            )

            st.divider()

            st.markdown(
                "### Verification Framework"
            )

            st.markdown(
                """
                - Review underlying complaint records.
                - Verify the pattern with department records.
                - Conduct field verification where appropriate.
                - Confirm or reject the proposed explanation.
                - Document the preventive intervention.
                """
            )

            st.info(
                "Recommendations are rule-based hypotheses. "
                "They are not automatically verified causes "
                "or instructions for adverse action."
            )


# =========================================================
# TAB 5 - DATA EXPLORER
# =========================================================

with tab_records:

    st.subheader("📋 Complaint Data Explorer")

    st.caption(
        "Explore complaint records under current filters."
    )

    search_text = st.text_input(
        "Search complaint records",
        placeholder="Search complaint text, district, locality..."
    )

    explorer_df = filtered_df.copy()

    if search_text:

        text_columns = [
            "Complaint_Text",
            "District",
            "Locality",
            "Department",
            "Category"
        ]

        search_mask = pd.Series(
            False,
            index=explorer_df.index
        )

        for col in text_columns:
            if col in explorer_df.columns:

                search_mask |= (
                    explorer_df[col]
                    .astype(str)
                    .str.contains(
                        search_text,
                        case=False,
                        na=False
                    )
                )

        explorer_df = explorer_df[
            search_mask
        ]

    st.metric(
        "Records Displayed",
        len(explorer_df)
    )

    st.dataframe(
        explorer_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Records",
        explorer_df.to_csv(
            index=False
        ).encode("utf-8"),
        "resolveiq_data.csv",
        "text/csv",
        key="download_records"
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#64748B;padding:10px;">
        <b>ResolveIQ</b> | Governance Intelligence Prototype<br>
        Synthetic Data • Pattern Detection • Human Verification
    </div>
    """,
    unsafe_allow_html=True
)