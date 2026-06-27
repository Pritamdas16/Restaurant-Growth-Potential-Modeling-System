import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------
# PAGE CONFIG
# ------------------------------------

st.set_page_config(
    page_title="Restaurant Growth Intelligence",
    page_icon="🍽️",
    layout="wide"
)

# ------------------------------------
# CUSTOM CSS
# ------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

h1 {
    color: #00D4FF;
    text-align: center;
}

h2, h3 {
    color: white;
}

div[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #31333F;
    padding: 20px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #00D4FF;
    font-size: 28px;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------------
# LOAD DATA
# ------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("restaurant_growth_final.csv")


df = load_data()

# ------------------------------------
# SIDEBAR
# ------------------------------------

st.sidebar.title("🍽️ Restaurant Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Cluster Analysis",
        "Restaurant Explorer"
    ]
)

st.sidebar.markdown("---")

cuisine = st.sidebar.multiselect(
    "Cuisine Type",
    sorted(df["CuisineType"].unique()),
    default=sorted(df["CuisineType"].unique())
)

segment = st.sidebar.multiselect(
    "Segment",
    sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

subregion = st.sidebar.multiselect(
    "Subregion",
    sorted(df["Subregion"].unique()),
    default=sorted(df["Subregion"].unique())
)

filtered_df = df[
    (df["CuisineType"].isin(cuisine))
    &
    (df["Segment"].isin(segment))
    &
    (df["Subregion"].isin(subregion))
]

# ------------------------------------
# DASHBOARD
# ------------------------------------

if page == "Dashboard":

    st.markdown(
        """
        <h1>
        🍽️ Restaurant Growth Intelligence System
        </h1>
        <p style='text-align:center;color:gray'>
        Strategic Classification & Growth Potential Dashboard
        </p>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Restaurants",
            len(filtered_df)
        )

    with c2:
        st.metric(
            "Average Revenue",
            f"${filtered_df['TotalRevenue'].mean():,.0f}"
        )

    with c3:
        st.metric(
            "Average Profit",
            f"${filtered_df['TotalProfit'].mean():,.0f}"
        )

    with c4:
        st.metric(
            "Average GPI",
            round(filtered_df["GPI"].mean(), 2)
        )

    st.markdown("---")

    st.subheader("Revenue vs Profit")

    fig = px.scatter(
        filtered_df,
        x="TotalRevenue",
        y="TotalProfit",
        color="Cluster",
        hover_name="RestaurantName",
        size="MonthlyOrders",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Top Growth Restaurants")

    top = filtered_df.nlargest(
        10,
        "GPI"
    )

    st.dataframe(
        top[
            [
                "RestaurantName",
                "CuisineType",
                "GPI",
                "Recommendation"
            ]
        ]
    )

# ------------------------------------
# CLUSTER ANALYSIS
# ------------------------------------

elif page == "Cluster Analysis":

    st.title("Cluster Analysis")

    fig = px.histogram(
        filtered_df,
        x="Cluster",
        color="Cluster",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    summary = (
        filtered_df
        .groupby("Cluster")[
            [
                "TotalRevenue",
                "TotalProfit",
                "GPI"
            ]
        ]
        .mean()
        .round(2)
    )

    st.dataframe(summary)

# ------------------------------------
# RESTAURANT EXPLORER
# ------------------------------------

elif page == "Restaurant Explorer":

    st.title("Restaurant Explorer")

    restaurant = st.selectbox(
        "Select Restaurant",
        sorted(filtered_df["RestaurantName"])
    )

    selected = filtered_df[
        filtered_df["RestaurantName"]
        == restaurant
    ]

    row = selected.iloc[0]

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Revenue",
            f"${row['TotalRevenue']:,.0f}"
        )

    with c2:
        st.metric(
            "Profit",
            f"${row['TotalProfit']:,.0f}"
        )

    with c3:
        st.metric(
            "GPI",
            round(row["GPI"], 2)
        )

    st.markdown("---")

    st.dataframe(selected)

# ------------------------------------
# DOWNLOAD BUTTON
# ------------------------------------

st.sidebar.markdown("---")

st.sidebar.download_button(
    label="Download Data",
    data=filtered_df.to_csv(index=False),
    file_name="restaurant_dashboard.csv",
    mime="text/csv"
)