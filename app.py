
from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
[data-testid="stMetric"] {
    background-color: #172235;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}
[data-testid="stMetricValue"] {
    color: #38bdf8;
}
[data-testid="stMetricLabel"] {
    color: #e2e8f0;
}
h1, h2, h3 {
    color: #e2e8f0 !important;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    data = pd.read_csv(
        BASE_DIR / "data" / "sales_data.csv"
    )
    data["Date"] = pd.to_datetime(data["Date"])
    return data.drop_duplicates().dropna()


df = load_data()

# SIDEBAR

st.sidebar.title("📊 Sales Analytics")
st.sidebar.caption("QSkill Python Development")

st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Product Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

cities = st.sidebar.multiselect(
    "City",
    sorted(df["City"].unique()),
    default=sorted(df["City"].unique())
)

dates = st.sidebar.date_input(
    "Date Range",
    value=(
        df["Date"].min().date(),
        df["Date"].max().date()
    )
)

if len(dates) != 2:
    st.info("Select a start and end date.")
    st.stop()

filtered = df[
    df["Category"].isin(categories)
    & df["City"].isin(cities)
    & (df["Date"].dt.date >= dates[0])
    & (df["Date"].dt.date <= dates[1])
].copy()

st.sidebar.divider()
st.sidebar.write("Developed by")
st.sidebar.markdown("**Kankala Pranay Chandra**")
st.sidebar.caption("Python Development Project")

# HEADER

st.title("Sales Analytics Dashboard")

st.caption(
    "Business Intelligence | Data Analysis | "
    "Interactive Visualizations"
)

st.info(
    "This dashboard uses synthetic sales data "
    "created for educational purposes."
)

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# KPI CARDS

revenue = filtered["Revenue"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
average_order = filtered["Revenue"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{revenue:,.0f}")
c2.metric("Total Orders", f"{orders:,}")
c3.metric("Average Order", f"₹{average_order:,.0f}")
c4.metric("Total Profit", f"₹{profit:,.0f}")

st.divider()

# CHART STYLING

plt.style.use("dark_background")


def style_chart(fig, ax):
    fig.patch.set_facecolor("#131d2d")
    ax.set_facecolor("#131d2d")
    ax.grid(alpha=0.15)
    fig.tight_layout()


def show_chart(fig):
    st.pyplot(fig)
    plt.close(fig)


tab1, tab2, tab3 = st.tabs([
    "📈 Analytics",
    "💡 Insights",
    "📋 Dataset"
])

# ANALYTICS TAB

with tab1:

    left, right = st.columns(2)

    with left:

        st.subheader("Category Revenue")

        category_sales = filtered.groupby(
            "Category"
        )["Revenue"].sum().sort_values()

        fig, ax = plt.subplots(figsize=(8, 5))

        category_sales.plot(
            kind="barh",
            color="#38bdf8",
            ax=ax
        )

        ax.set_xlabel("Revenue (INR)")
        ax.set_ylabel("Category")

        style_chart(fig, ax)
        show_chart(fig)

    with right:

        st.subheader("Revenue vs Profit")

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.scatterplot(
            data=filtered,
            x="Revenue",
            y="Profit",
            hue="Category",
            alpha=0.7,
            ax=ax
        )

        style_chart(fig, ax)
        show_chart(fig)

    left, right = st.columns(2)

    with left:

        st.subheader("Correlation Heatmap")

        columns = [
            "Quantity",
            "Unit_Price",
            "Discount",
            "Revenue",
            "Profit",
            "Customer_Rating"
        ]

        fig, ax = plt.subplots(figsize=(8, 6))

        sns.heatmap(
            filtered[columns].corr(),
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            center=0,
            ax=ax
        )

        style_chart(fig, ax)
        show_chart(fig)

    with right:

        st.subheader("Monthly Revenue Trend")

        monthly = (
            filtered.set_index("Date")["Revenue"]
            .resample("MS")
            .sum()
        )

        fig, ax = plt.subplots(figsize=(8, 6))

        ax.plot(
            monthly.index,
            monthly.values,
            color="#38bdf8",
            marker="o",
            linewidth=2.5
        )

        ax.fill_between(
            monthly.index,
            monthly.values,
            alpha=0.15,
            color="#38bdf8"
        )

        ax.set_ylabel("Revenue (INR)")
        fig.autofmt_xdate()

        style_chart(fig, ax)
        show_chart(fig)

    st.subheader("City-wise Revenue")

    city_sales = filtered.groupby(
        "City"
    )["Revenue"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(12, 4))

    city_sales.plot(
        kind="bar",
        color="#2dd4bf",
        ax=ax
    )

    ax.set_ylabel("Revenue (INR)")

    style_chart(fig, ax)
    show_chart(fig)

# INSIGHTS TAB

with tab2:

    st.header("Business Insights")

    category_sales = filtered.groupby(
        "Category"
    )["Revenue"].sum()

    city_sales = filtered.groupby(
        "City"
    )["Revenue"].sum()

    monthly = (
        filtered.set_index("Date")["Revenue"]
        .resample("MS")
        .sum()
    )

    margin = profit / revenue * 100 if revenue else 0

    st.success(
        f"Top performing category: "
        f"{category_sales.idxmax()}"
    )

    st.info(
        f"Highest revenue city: "
        f"{city_sales.idxmax()}"
    )

    st.info(
        f"Best performing month: "
        f"{monthly.idxmax().strftime('%B %Y')}"
    )

    st.metric("Profit Margin", f"{margin:.2f}%")

    st.metric(
        "Average Customer Rating",
        f"{filtered['Customer_Rating'].mean():.2f}/5"
    )

    st.subheader("Statistical Summary")

    st.dataframe(
        filtered.describe().round(2),
        use_container_width=True
    )

    st.caption(
        "Insights are based on the filtered "
        "synthetic dataset."
    )

# DATASET TAB

with tab3:

    st.header("Sales Dataset")

    st.write(f"Total filtered records: {len(filtered):,}")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Filtered CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Sales Analytics Dashboard | "
    "Developed by Kankala Pranay Chandra | "
    "QSkill Python Development Internship"
)
