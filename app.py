
# import streamlit as st
# import pandas as pd

# st.title("Sales Data Analytics Dashboard")

# st.header("Welcome to My Dashboard")

# df = pd.read_csv("sales_dummy_raw.csv")


# # Calculate KPIs

# total_sales = df["Sales"].sum()
# total_quantity = df["Quantity"].sum()
# total_records = len(df)

# # Display KPI cards

# st.subheader("Sales Overview")

# col1, col2, col3 = st.columns(3)

# col1.metric("Total Sales", f"₹{total_sales:,.2f}")

# col2.metric("Total Quantity", total_quantity)

# col3.metric("Total Records", total_records)



# st.subheader("Sales by Region")

# region_sales = df.groupby("Region")["Sales"].sum()

# st.bar_chart(region_sales)



# st.subheader("Monthly Sales Trend")

# df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

# monthly_sales = df.groupby("Month")["Sales"].sum()

# st.line_chart(monthly_sales)



# st.subheader("Sales by Category")

# category_sales = df.groupby("Category")["Sales"].sum()

# st.bar_chart(category_sales)



# st.subheader("Sales Dataset")

# st.dataframe(df)



import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: #FFFFFF;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

</style>
""", unsafe_allow_html=True)


# Load dataset
df = pd.read_csv("sales_dummy_raw.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

df["Region"] = df["Region"].fillna("Unknown").astype(str)

df["Category"] = df["Category"].fillna("Unknown").astype(str)

# Sidebar filters

st.sidebar.title("Dashboard Filters")

regions = ["All"] + sorted(df["Region"].unique().tolist())

selected_region = st.sidebar.selectbox(
    "Select Region",
    regions
)

categories = ["All"] + sorted(df["Category"].unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)



# Date range filter

start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["Order_Date"].min().date(),
        df["Order_Date"].max().date()
    )
)



# Apply filters

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

filtered_df = filtered_df[
    (filtered_df["Order_Date"].dt.date >= start_date) &
    (filtered_df["Order_Date"].dt.date <= end_date)
]



# Dashboard title
st.title("📊 Sales Analytics Dashboard")

st.markdown(
    "### Business Performance Overview"
)

st.markdown("---")


# Calculate KPIs
total_sales = filtered_df["Sales"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_records = len(filtered_df)


# KPI section
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Total Sales",
    f"₹{total_sales:,.2f}"
)

col2.metric(
    "📦 Total Quantity",
    f"{total_quantity:,.0f}"
)

col3.metric(
    "📋 Total Orders",
    total_records
)

st.markdown("---")


# Sales by Region
st.subheader("Sales Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🌍 Sales by Region")

    region_sales = filtered_df.groupby("Region")["Sales"].sum()

    st.bar_chart(region_sales, color="#38BDF8")


# Monthly Sales
with col2:
    st.markdown("#### 📈 Monthly Sales Trend")

    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

    monthly_sales = filtered_df.groupby("Month")["Sales"].sum()

    st.line_chart(monthly_sales, color="#22C55E")


# Category Sales
col3, col4 = st.columns(2)

with col3:
    st.markdown("#### 🛍️ Sales by Category")

    category_sales = filtered_df.groupby("Category")["Sales"].sum()

    st.bar_chart(category_sales, color="#A78BFA")



# Top 5 Products
with col4:
    st.markdown("#### 🏆 Top 5 Products")

    product_sales = filtered_df.groupby("Product")["Sales"].sum()

    top_products = product_sales.nlargest(5)

    st.bar_chart(top_products, color="#F59E0B")


# Dataset
st.markdown("---")

st.subheader("📄 Sales Data")

st.dataframe(filtered_df, use_container_width=True)



# Download filtered sales data

st.markdown("---")

st.subheader("Download Sales Report")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="Sales_Report.csv",
    mime="text/csv"
)



# Dashboard Footer

st.markdown("---")

st.markdown(
    """
    <div style="text-align: center; color: #94A3B8; padding: 15px;">
        <h4>Sales Data Analytics Dashboard</h4>
        <p>Developed using Python, Pandas and Streamlit</p>
        <p>Data Analytics Project | By Revati Deshpande </p>
    </div>
    """,
    unsafe_allow_html=True
)
