import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Manager & Cashier Billing System",
    page_icon="🛒",
    layout="centered"
)

st.title("🛒 Billing Management System")
st.write("Manager & Cashier Login Portal")

# Demo credentials (for learning purposes only)
MANAGER_USER_ID = "manager@12"
MANAGER_PASSWORD = "manager@pwd_12"
CASHIER_USER_ID = "cashier@12"
CASHIER_PASSWORD = "cashier@pwd_12"


def manager(offer=0):
    """Return a lambda that applies the given discount percentage."""
    return lambda total_mrp: total_mrp - (total_mrp * offer / 100)


# Initialize session state
defaults = {
    "offer": 0.0,
    "manager_login": False,
    "cashier_login": False,
    "products": [],
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Manager login
st.header("👨‍💼 Manager Login")

with st.form("manager_form"):
    manager_userid_now = st.text_input("Enter Manager User ID")
    manager_password_now = st.text_input(
        "Enter Manager Password",
        type="password"
    )
    manager_submit = st.form_submit_button(
        "Manager Login",
        use_container_width=True
    )

if manager_submit:
    if (
        manager_userid_now == MANAGER_USER_ID
        and manager_password_now == MANAGER_PASSWORD
    ):
        st.session_state.manager_login = True
        st.success("Manager login successful!")
    else:
        st.error("Invalid Manager User ID or Password!")


# Manager offer settings
if st.session_state.manager_login:
    st.subheader("🎯 Set Today's Offer")

    with st.form("offer_form"):
        offer_per = st.number_input(
            "Enter Offer Percentage (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(st.session_state.offer),
            step=1.0
        )
        offer_submit = st.form_submit_button(
            "Update Offer",
            use_container_width=True
        )

    if offer_submit:
        st.session_state.offer = offer_per
        st.success(f"Today's offer updated to {offer_per:g}%")

    if st.button("Manager Logout"):
        st.session_state.manager_login = False
        st.rerun()


st.divider()


# Cashier login
st.header("🧾 Cashier Login")

with st.form("cashier_form"):
    cashier_userid_now = st.text_input("Enter Cashier User ID")
    cashier_password_now = st.text_input(
        "Enter Cashier Password",
        type="password"
    )
    cashier_submit = st.form_submit_button(
        "Cashier Login",
        use_container_width=True
    )

if cashier_submit:
    if (
        cashier_userid_now == CASHIER_USER_ID
        and cashier_password_now == CASHIER_PASSWORD
    ):
        st.session_state.cashier_login = True
        st.success("Cashier login successful!")
    else:
        st.error("Invalid Cashier User ID or Password!")


# Cashier billing
if st.session_state.cashier_login:
    st.divider()
    st.subheader("🛍️ Product Billing")

    with st.form("product_form"):
        product_name = st.text_input("Enter Product Name")
        product_price = st.number_input(
            "Enter Product Price (₹)",
            min_value=0.01,
            value=100.0
        )
        quantity = st.number_input(
            "Enter Product Quantity",
            min_value=1,
            value=1,
            step=1
        )
        add_product = st.form_submit_button(
            "➕ Add Product",
            use_container_width=True
        )

    if add_product:
        if product_name.strip():
            product_total = product_price * quantity
            st.session_state.products.append({
                "Product": product_name.strip(),
                "Price": product_price,
                "Quantity": quantity,
                "Total": product_total,
            })
            st.success("Product added successfully!")
            st.rerun()
        else:
            st.warning("Please enter a product name.")

    if st.session_state.products:
        st.subheader("📋 Current Bill")
        df = pd.DataFrame(st.session_state.products)
        st.dataframe(df, use_container_width=True, hide_index=True)

        total_mrp_value = sum(
            item["Total"] for item in st.session_state.products
        )

        billing_formula = manager(st.session_state.offer)
        discount_amount = total_mrp_value * st.session_state.offer / 100
        final_amount = billing_formula(total_mrp_value)

        st.divider()
        st.subheader("💰 Final Bill Summary")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total MRP", f"₹{total_mrp_value:.2f}")
            st.metric("Discount", f"{st.session_state.offer:g}%")
        with col2:
            st.metric("Discount Amount", f"₹{discount_amount:.2f}")
            st.metric("Amount to Pay", f"₹{final_amount:.2f}")

        st.success(f"Customer has to pay ₹{final_amount:.2f}")

        if st.button("🗑️ Clear Bill", use_container_width=True):
            st.session_state.products = []
            st.rerun()
    else:
        st.info("No products added yet.")

    if st.button("Cashier Logout"):
        st.session_state.cashier_login = False
        st.rerun()


st.divider()
st.caption(
    "Billing Management System | Developed using Python & Streamlit"
)
