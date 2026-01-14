import streamlit as st
import pandas as pd
from report_generator import generate_pdf_report

from etl import (
    driver_efficiency,
    delivery_times,
    item_popularity,
    load_all_raw,
)

# --------- CACHED LOADERS ---------
@st.cache_data
def get_raw_data():
    return load_all_raw()

@st.cache_data
def get_driver_efficiency():
    return driver_efficiency()

@st.cache_data
def get_delivery_times():
    return delivery_times()

@st.cache_data
def get_item_popularity():
    return item_popularity()


# --------- LAYOUT SETTINGS ---------
st.set_page_config(
    page_title="Restaurant Delivery Analytics",
    layout="wide",
)

st.title("Restaurant Delivery Analytics Dashboard")


# --------- SIDEBAR NAV ---------
page = st.sidebar.radio(
    "Go to",
    ["Overview", "Drivers", "Delivery Times", "Menu Items", "Reports"],
)


# --------- PAGE: OVERVIEW ---------
if page == "Overview":
    st.subheader("Overview")

    data = get_raw_data()
    orders = data["orders"]
    ratings = data["ratings"]
    drivers = data["drivers"]
    customers = data["customers"]
    restaurants = data["restaurants"]

    total_orders = len(orders)
    total_revenue = float(orders["TOTALPRICE"].sum()) if not orders.empty else 0.0
    avg_rating = float(ratings["ITEMRATING"].mean()) if not ratings.empty else 0.0
    num_drivers = len(drivers)
    num_customers = len(customers)
    num_restaurants = len(restaurants)

    col1, col2, col3 = st.columns(3)
    col4, col5, col6 = st.columns(3)

    col1.metric("Total Orders", total_orders)
    col2.metric("Total Revenue", f"${total_revenue:,.2f}")
    col3.metric("Average Rating", f"{avg_rating:.2f}")

    col4.metric("Drivers", num_drivers)
    col5.metric("Customers", num_customers)
    col6.metric("Restaurants", num_restaurants)

    st.markdown("---")

    # Quick charts
    st.markdown("### Orders by Hour")
    dt = get_delivery_times()
    if not dt.empty:
        chart_data = dt[["ORDTIME", "orders_count"]].set_index("ORDTIME")
        st.bar_chart(chart_data)
    else:
        st.info("No order data yet.")

    st.markdown("### Top Menu Items")
    items = get_item_popularity()
    if not items.empty:
        top_n = st.slider("Show top N items", min_value=1, max_value=len(items), value=min(5, len(items)))
        items_sorted = items.sort_values("times_ordered", ascending=False).head(top_n)
        chart_items = items_sorted[["ITEMNAME", "times_ordered"]].set_index("ITEMNAME")
        st.bar_chart(chart_items)
    else:
        st.info("No menu item data yet.")


# --------- PAGE: DRIVERS ---------
elif page == "Drivers":
    st.subheader("Driver Efficiency")

    df = get_driver_efficiency()

    if df.empty:
        st.info("No driver/order data yet.")
    else:
        # nicer column order
        cols = [
            "DRVID", "DRVFRNAME", "DRVLSNAME",
            "orders_count", "total_revenue", "avg_rating"
        ]
        cols = [c for c in cols if c in df.columns]
        df_view = df[cols].copy()

        st.markdown("### Driver Performance Table")
        st.dataframe(df_view, use_container_width=True)

        st.markdown("### Orders per Driver")
        chart_data = df_view.set_index("DRVID")[["orders_count"]]
        st.bar_chart(chart_data)

        st.markdown("### Revenue per Driver")
        chart_data2 = df_view.set_index("DRVID")[["total_revenue"]]
        st.bar_chart(chart_data2)

        # driver filter
        st.markdown("### Driver Details")
        ids = df_view["DRVID"].tolist()
        selected_id = st.selectbox("Select driver", ids)
        row = df_view[df_view["DRVID"] == selected_id].iloc[0]
        st.write(f"**Name:** {row.get('DRVFRNAME', '')} {row.get('DRVLSNAME', '')}")
        st.write(f"**Orders:** {int(row['orders_count'])}")
        st.write(f"**Revenue:** ${row['total_revenue']:.2f}")
        st.write(f"**Average Rating:** {row['avg_rating']:.2f}")


# --------- PAGE: DELIVERY TIMES ---------
elif page == "Delivery Times":
    st.subheader("Delivery Time Patterns")

    dt = get_delivery_times()

    if dt.empty:
        st.info("No orders yet.")
    else:
        st.markdown("### Orders by Hour")
        chart_data = dt[["ORDTIME", "orders_count"]].set_index("ORDTIME")
        st.bar_chart(chart_data)

        st.markdown("### Revenue by Hour")
        chart_data2 = dt[["ORDTIME", "revenue"]].set_index("ORDTIME")
        st.bar_chart(chart_data2)

        st.markdown("### Raw Data")
        st.dataframe(dt, use_container_width=True)


# --------- PAGE: MENU ITEMS ---------
elif page == "Menu Items":
    st.subheader("Popular Menu Items")

    items = get_item_popularity()

    if items.empty:
        st.info("No menu item orders yet.")
    else:
        st.markdown("### Item Popularity Table")
        st.dataframe(items, use_container_width=True)

        st.markdown("### Top Items by Orders")
        top_n = st.slider(
            "Show top N items",
            min_value=1,
            max_value=len(items),
            value=min(5, len(items)),
            key="top_items_slider",
        )
        items_sorted = items.sort_values("times_ordered", ascending=False).head(top_n)
        chart_data = items_sorted[["ITEMNAME", "times_ordered"]].set_index("ITEMNAME")
        st.bar_chart(chart_data)


# --------- PAGE: REPORTS (placeholder for PDF) ---------
elif page == "Reports":
    st.subheader("Reports")

    st.write(
        "Generate a PDF summary with key KPIs, top drivers, "
        "and popular menu items based on the current data."
    )

    if st.button("Generate PDF report"):
        with st.spinner("Generating PDF..."):
            pdf_bytes = generate_pdf_report()

        st.success("Report generated! You can download it below.")

        st.download_button(
            label="Download PDF report",
            data=pdf_bytes,
            file_name="delivery_report.pdf",
            mime="application/pdf",
        )


