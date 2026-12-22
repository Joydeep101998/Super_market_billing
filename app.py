
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Smart Billing System",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f5f7ff, #eef2ff);
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #4338ca;
        text-align: center;
        padding: 10px;
    }

    .sub-title {
        text-align: center;
        color: #64748b;
        font-size: 17px;
        margin-bottom: 25px;
    }

    .welcome-card {
        background: linear-gradient(120deg, #6366f1, #8b5cf6);
        padding: 25px;
        border-radius: 18px;
        color: white;
        text-align: center;
        margin-bottom: 25px;
    }

    .welcome-card h2 {
        color: white;
    }

    .info-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.04);
        margin-bottom: 15px;
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
        border: none;
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        color: white;
    }

    .stButton > button:hover {
        background: #4338ca;
        color: white;
        border: none;
    }

    [data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 14px;
        border: 1px solid #e2e8f0;
    }

    h1, h2, h3 {
        color: #312e81;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

defaults = {
    "offer": 0.0,
    "manager_login": False,
    "cashier_login": False,
    "products": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- LOGIN CREDENTIALS ----------------

manager_userid_d = "manager@12"
manager_password_d = "manager@pwd_12"

cashier_userid_d = "cashier@12"
cashier_password_d = "cashier@pwd_12"


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🛒 SMART BILLING SYSTEM</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    '✨ Smart Shopping | Easy Billing | Happy Customers ✨'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="welcome-card">
    <h2>Welcome to Smart Billing! 🛍️</h2>
    <p>Your simple and smart solution for daily store management.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("🛒 Smart Billing")
st.sidebar.caption("Management Dashboard")

if st.session_state.manager_login:
    st.sidebar.success("👨‍💼 Manager Logged In")

if st.session_state.cashier_login:
    st.sidebar.success("🧾 Cashier Logged In")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "👨‍💼 Manager Portal",
        "🧾 Cashier Portal"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### 🎯 Today's Offer")
st.sidebar.metric("Discount", f"{st.session_state.offer:.0f}%")

st.sidebar.caption("Made with ❤️ using Python & Streamlit")


# ---------------- HOME PAGE ----------------

if page == "🏠 Home":

    st.header("🌟 Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("👨‍💼 Manager", "Active" if
                  st.session_state.manager_login else "Offline")

    with col2:
        st.metric("🧾 Cashier", "Active" if
                  st.session_state.cashier_login else "Offline")

    with col3:
        st.metric("🎯 Today's Discount",
                  f"{st.session_state.offer}%")

    st.divider()

    st.subheader("🚀 Quick Access")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>👨‍💼 Manager Portal</h3>
            <p>Manage today's special offers and discounts.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Manager Portal", use_container_width=True):
            st.session_state.selected_page = "👨‍💼 Manager Portal"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🧾 Cashier Portal</h3>
            <p>Add products and generate customer bills.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Cashier Portal", use_container_width=True):
            st.session_state.selected_page = "🧾 Cashier Portal"
            st.rerun()


# ---------------- MANAGER PORTAL ----------------

elif page == "👨‍💼 Manager Portal":

    st.header("👨‍💼 Manager Dashboard")
    st.write("Manage your store's daily discounts.")

    if not st.session_state.manager_login:

        st.info("🔐 Please login to access the Manager Dashboard.")

        with st.form("manager_form"):

            userid = st.text_input("📧 Manager User ID")

            password = st.text_input(
                "🔑 Manager Password",
                type="password"
            )

            login = st.form_submit_button(
                "🚀 Login as Manager",
                use_container_width=True
            )

            if login:
                if userid == manager_userid_d and password == manager_password_d:
                    st.session_state.manager_login = True
                    st.success("Welcome Manager! Login successful 🎉")
                    st.rerun()
                else:
                    st.error("Invalid User ID or Password!")

    else:

        st.success("Welcome back, Manager! 👋")

        st.markdown("### 🎯 Set Today's Special Offer")

        with st.form("offer_form"):

            offer = st.number_input(
                "Discount Percentage (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(st.session_state.offer),
                step=1.0
            )

            update = st.form_submit_button(
                "💾 Update Today's Offer",
                use_container_width=True
            )

            if update:
                st.session_state.offer = offer
                st.success(f"🎉 Offer updated successfully to {offer}%!")
                st.rerun()

        st.markdown("### 📊 Current Offer")

        st.metric(
            "Active Discount",
            f"{st.session_state.offer}%"
        )

        if st.button("🚪 Manager Logout"):
            st.session_state.manager_login = False
            st.rerun()


# ---------------- CASHIER PORTAL ----------------

elif page == "🧾 Cashier Portal":

    st.header("🧾 Cashier Dashboard")

    if not st.session_state.cashier_login:

        st.info("🔐 Please login to access the Billing Dashboard.")

        with st.form("cashier_form"):

            userid = st.text_input("📧 Cashier User ID")

            password = st.text_input(
                "🔑 Cashier Password",
                type="password"
            )

            login = st.form_submit_button(
                "🚀 Login as Cashier",
                use_container_width=True
            )

            if login:
                if userid == cashier_userid_d and password == cashier_password_d:
                    st.session_state.cashier_login = True
                    st.success("Welcome Cashier! Login successful 🎉")
                    st.rerun()
                else:
                    st.error("Invalid User ID or Password!")

    else:

        st.success("Welcome Cashier! Let's create a bill 🛍️")

        st.markdown("### ➕ Add New Product")

        with st.form("product_form"):

            col1, col2, col3 = st.columns(3)

            with col1:
                product_name = st.text_input("📦 Product Name")

            with col2:
                product_price = st.number_input(
                    "💰 Price (₹)",
                    min_value=0.01,
                    value=100.0,
                    step=10.0
                )

            with col3:
                quantity = st.number_input(
                    "🔢 Quantity",
                    min_value=1,
                    value=1,
                    step=1
                )

            add_product = st.form_submit_button(
                "➕ Add to Cart",
                use_container_width=True
            )

            if add_product:

                if product_name.strip():

                    total = product_price * quantity

                    st.session_state.products.append({
                        "Product": product_name.strip(),
                        "Price": product_price,
                        "Quantity": quantity,
                        "Total": total
                    })

                    st.success("Product added to cart! 🛒")
                    st.rerun()

                else:
                    st.warning("Please enter a product name.")

        st.divider()

        # ---------------- SHOPPING CART ----------------

        st.subheader("🛒 Shopping Cart")

        if st.session_state.products:

            df = pd.DataFrame(st.session_state.products)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### 🗑️ Remove Product")

            product_options = list(range(len(st.session_state.products)))

            selected = st.selectbox(
                "Select product to remove",
                product_options,
                format_func=lambda i: (
                    f"{st.session_state.products[i]['Product']} "
                    f"(Qty: {st.session_state.products[i]['Quantity']})"
                )
            )

            if st.button("❌ Remove Selected Product"):
                st.session_state.products.pop(selected)
                st.rerun()

            # ---------------- BILL CALCULATION ----------------

            total_mrp = sum(
                item["Total"]
                for item in st.session_state.products
            )

            # Lambda Function
            def manager(offer=0):
                return lambda total_mrp: (
                    total_mrp - (total_mrp * offer / 100)
                )

            billing_formula = manager(st.session_state.offer)

            discount_amount = (
                total_mrp * st.session_state.offer / 100
            )

            final_amount = billing_formula(total_mrp)

            # ---------------- BILL SUMMARY ----------------

            st.divider()

            st.subheader("💰 Final Bill Summary")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("🛍️ Total MRP", f"₹{total_mrp:.2f}")

            with col2:
                st.metric(
                    "🎯 Discount",
                    f"₹{discount_amount:.2f}"
                )

            with col3:
                st.metric(
                    "💳 Final Amount",
                    f"₹{final_amount:.2f}"
                )

            st.success(
                f"🎉 Customer has to pay ₹{final_amount:.2f}"
            )

            if st.button("🗑️ Clear Entire Bill", use_container_width=True):
                st.session_state.products = []
                st.rerun()

        else:
            st.info("🛒 Your shopping cart is empty. Add some products!")

        st.divider()

        if st.button("🚪 Cashier Logout"):
            st.session_state.cashier_login = False
            st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:15px;">
        🛒 <b>Smart Billing System</b><br>
        Made with ❤️ using Python & Streamlit
        <br>© 2026 All Rights Reserved
    </div>
    """,
    unsafe_allow_html=True
)
