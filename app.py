import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Echoes Brew Management System",
    page_icon="☕"
)

# Store data during the app session
if "menu" not in st.session_state:
    st.session_state.menu = {
        "Americano": 8.00,
        "Latte": 10.00,
        "Chocolate": 9.00,
        "Matcha": 11.00
    }

if "orders" not in st.session_state:
    st.session_state.orders = []

st.title("☕ Echoes Brew Coffee Shop")
st.subheader("Coffee Shop Management System")

page = st.sidebar.selectbox(
    "Select Module",
    ["Menu Management", "Order Management",
     "Order Status", "Sales Report"]
)

# 1. MENU MANAGEMENT
if page == "Menu Management":
    st.header("Menu Management")

    st.subheader("Available Menu")
    for item, price in st.session_state.menu.items():
        st.write(f"{item} - RM {price:.2f}")

    st.subheader("Add New Menu Item")
    name = st.text_input("Item Name")
    price = st.number_input("Price (RM)", min_value=0.0)

    if st.button("Add Item"):
        if name.strip() and price > 0:
            st.session_state.menu[name] = price
            st.success("Menu item added!")
        else:
            st.warning("Please enter a valid name and price.")

    st.subheader("Delete Menu Item")
    if st.session_state.menu:
        selected = st.selectbox(
            "Select item",
            list(st.session_state.menu.keys())
        )
        if st.button("Delete Item"):
            del st.session_state.menu[selected]
            st.success("Menu item deleted!")
            st.rerun()

# 2. ORDER MANAGEMENT
elif page == "Order Management":
    st.header("Order Management")

    if st.session_state.menu:
        item = st.selectbox(
            "Select Menu Item",
            list(st.session_state.menu.keys())
        )
        quantity = st.number_input(
            "Quantity", min_value=1, step=1
        )

        if st.button("Place Order"):
            order_id = len(st.session_state.orders) + 1
            total = st.session_state.menu[item] * quantity

            order = {
                "Order ID": order_id,
                "Item": item,
                "Quantity": quantity,
                "Total": total,
                "Status": "Pending",
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            st.session_state.orders.append(order)
            st.success(f"Order #{order_id} created!")
            st.write(f"Total: RM {total:.2f}")
    else:
        st.info("Please add menu items first.")

# 3. ORDER STATUS
elif page == "Order Status":
    st.header("Order Status Management")

    if st.session_state.orders:
        for order in st.session_state.orders:
            st.write(
                f"Order #{order['Order ID']} - "
                f"{order['Item']} - "
                f"{order['Status']}"
            )

            new_status = st.selectbox(
                "Update Status",
                ["Pending", "Preparing", "Completed"],
                key=f"status_{order['Order ID']}"
            )

            order["Status"] = new_status
    else:
        st.info("No orders available.")

# 4. SALES REPORT
elif page == "Sales Report":
    st.header("Sales Report")

    completed_orders = [
        order for order in st.session_state.orders
        if order["Status"] == "Completed"
    ]

    total_sales = sum(
        order["Total"] for order in completed_orders
    )

    st.metric("Total Completed Sales", f"RM {total_sales:.2f}")
    st.metric("Completed Orders", len(completed_orders))

    if completed_orders:
        st.write("Completed Sales Details")
        st.dataframe(completed_orders)
    else:
        st.info("No completed sales yet.")

