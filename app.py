
import pandas as pd
import streamlit as st

# Load the dataset
df = pd.read_csv("sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Adjust dates so the latest order date is always yesterday
yesterday = pd.Timestamp.today().normalize() - pd.Timedelta(days=1)
date_shift = yesterday - df["order_date"].max()
df["order_date"] = df["order_date"] + date_shift

# Dashboard title
st.title("Sales KPI Dashboard")

# Region filter
regions = ["All"] + sorted(df["region"].unique().tolist())
selected_region = st.selectbox("Select Region", regions)

if selected_region != "All":
    df = df[df["region"] == selected_region]

# Yesterday's business performance
yesterday_data = df[df["order_date"] == yesterday]

total_revenue = yesterday_data["revenue"].sum()
order_count = yesterday_data["order_id"].nunique()
average_order_value = total_revenue / order_count if order_count > 0 else 0

# KPI cards
st.subheader("Yesterday's Performance")

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"€{total_revenue:,.2f}")
col2.metric("Number of Orders", order_count)
col3.metric("Average Order Value", f"€{average_order_value:,.2f}")

# Daily revenue over the last 30 days
st.subheader("Daily Revenue – Last 30 Days")

start_date = yesterday - pd.Timedelta(days=29)

last_30_days = df[df["order_date"].between(start_date, yesterday)]

daily_revenue = last_30_days.groupby("order_date")["revenue"].sum()
daily_revenue = daily_revenue.reindex(
    pd.date_range(start_date, yesterday), fill_value=0
)

st.line_chart(daily_revenue)

# Revenue by product category
st.subheader("Revenue by Product Category")

category_revenue = last_30_days.groupby("product_category")["revenue"].sum()

st.bar_chart(category_revenue)
