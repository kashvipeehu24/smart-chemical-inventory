import streamlit as st
from inventory import add_chemical, get_inventory
from analytics import (
get_total_chemicals, 
get_average_stock, 
get_total_inventory_value,
get_low_stock_chemicals
)

# -----------------------------
# Page Title
# -----------------------------
st.title("🧪 Smart Chemical Inventory Analytics")

# -----------------------------
# Analytics Dashboard
# -----------------------------
st.header("📊 Analytics Dashboard")

total_chemicals = get_total_chemicals()
average_stock = get_average_stock()
total_inventory_value = get_total_inventory_value()
low_stock = get_low_stock_chemicals()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Chemicals",
        value=total_chemicals
    )

with col2:
    st.metric(
        label="Average Stock",
        value=round(average_stock, 2)
    )

with col3:
    st.metric(
        label="Inventory Value (₹)",
        value=f"₹{total_inventory_value:,.2f}"
    )

st.divider()

# -----------------------------
# Add Chemical
# -----------------------------
st.header("➕ Add Chemical")

chemical_name = st.text_input("Chemical Name")

stock = st.number_input(
    "Stock Quantity",
    min_value=0
)

unit = st.text_input(
    "Unit (L, Kg, g, etc.)"
)

price_per_unit = st.number_input(
    "Price Per Unit",
    min_value=0.0
)

monthly_consumption = st.number_input(
    "Monthly Consumption",
    min_value=0
)

expiry_days = st.number_input(
    "Expiry Days",
    min_value=0
)

if st.button("Add Chemical"):

    add_chemical(
        chemical_name,
        stock,
        unit,
        price_per_unit,
        monthly_consumption,
        expiry_days
    )

    st.success("✅ Chemical added successfully!")
    st.rerun()

st.divider()

# -----------------------------
# Current Inventory
# -----------------------------
st.header("📋 Current Inventory")

inventory = get_inventory()

st.table(inventory)

st.divider()

st.header("⚠ Low Stock Alerts")

if len(low_stock) == 0:
    st.success("All chemicals have sufficient stock.")
else:
    for chemical in low_stock:
        st.warning(f"{chemical} is running low on stock!")