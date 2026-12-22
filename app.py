
import streamlit as st
import pandas as pd
from datetime import datetime

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Smart Billing POS",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eff6ff);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.main-header {
    background: linear-gradient(120deg, #4f46e5, #7c3aed, #9333ea);
    padding: 30px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(79,70,229,0.2);
}

.main-header h1 {
    color: white;
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 5px;
}

.main-header p {
    color: #ede9fe;
    font-size: 15px;
}

.section-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 4px 15px rgba(0,0,0,0.04);
    margin-bottom: 15px;
}

.stat-card {
    background: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #e5e7eb;
    text-align: center;
}

.stat-card h3 {
    color: #6366f1;
    font-size: 25px;
    margin: 5px;
}

.stat-card p {
    color: #64748b;
    margin: 0;
}

.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 43px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4338ca, #7c3aed);
    color: white;
    transform: translateY(-2px);
}

.stDownloadButton > button {
    border-radius: 10px;
    font-weight: 600;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #e5e7eb;
}

[data-testid="stSidebar"] {
    background: #f8f7ff;
}

h1, h2, h3 {
    color: #312e81;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# DEFAULT CREDENTIALS
# ==================================================

manager_userid_d = "manager@12"
manager_password_d = "manager@pwd_12"

cashier_userid_d = "cashier@12"
cashier_password_d = "cashier@pwd_12"


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "offer": 0.0,
    "manager_login": False,
    "cashier_login": False,
    "products": [],
    "next_id": 1
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def calculate_bill(offer=0):
    """Lambda function for discount calculation."""

    return lambda total_mrp: (
        total_mrp - (total_mrp * offer / 100)
    )


def get_bill_summary():

    total_mrp = sum(
        item["Total"] for item in st.session_state.products
    )

    discount = (
        total_mrp * st.session_state.offer / 100
    )

    billing_formula = calculate_bill(st.session_state.offer)

    final_amount = billing_formula(total_mrp)

    return total_mrp, discount, final_amount


# ==================================================
# MAIN HEADER
# ==================================================

st.markdown("""
<div class="main-header">
    <h1>🛒 SMART BILLING POS</h1>
    <p>✨ Smart Shopping • Easy Billing • Happy Customers ✨</p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.markdown("# 🛒 Smart POS")
st.sidebar.caption("Your Store Management Partner")

st.sidebar.divider()

page = st.sidebar.radio(
    "📌 MAIN MENU",
    [
        "🏠 Home",
        "👨‍💼 Manager Dashboard",
        "🧾 Cashier Dashboard"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### 👤 Login Status")

st.sidebar.write(
    "👨‍💼 Manager: " +
    ("🟢 Online" if st.session_state.manager_login else "🔴 Offline")
)

st.sidebar.write(
    "🧾 Cashier: " +
    ("🟢 Online" if st.session_state.cashier_login else "🔴 Offline")
)

st.sidebar.divider()

st.sidebar.markdown("### 🎯 Today's Special Offer")

st.sidebar.metric(
    "Discount Available",
    f"{st.session_state.offer:.0f}%"
)

st.sidebar.caption("Made with ❤️ using Python & Streamlit")


# ==================================================
# HOME DASHBOARD
# ==================================================

if page == "🏠 Home":

    st.subheader("🌟 Welcome to Your Store!")

    st.write(
        "Manage your store, update offers and generate "
        "customer bills from one place."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "👨‍💼 Manager Status",
            "Active" if st.session_state.manager_login else "Offline"
        )

    with col2:
        st.metric(
            "🧾 Cashier Status",
            "Active" if st.session_state.cashier_login else "Offline"
        )

    with col3:
        st.metric(
            "🎯 Current Offer",
            f"{st.session_state.offer}%"
        )

    st.divider()

    st.subheader("🚀 Explore Your Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h2>👨‍💼 Manager Zone</h2>
            <p>Manage today's discounts and special offers.</p>
            <h3>🎯 Offer Management</h3>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Manager Dashboard", use_container_width=True):
            st.session_state.home_navigation = "👨‍💼 Manager Dashboard"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="section-card">
            <h2>🧾 Cashier Zone</h2>
            <p>Add products, calculate bills and serve customers.</p>
            <h3>🛍️ Easy Billing</h3>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Cashier Dashboard", use_container_width=True):
            st.session_state.home_navigation = "🧾 Cashier Dashboard"
            st.rerun()


# ==================================================
# HOME BUTTON NAVIGATION
# ==================================================

# The sidebar radio is the main navigation.
# This section keeps Home quick-access buttons functional.

if "home_navigation" in st.session_state:
    if page == "🏠 Home":
        st.sidebar.info(
            "Quick access selected: " +
            st.session_state.home_navigation
        )
        st.sidebar.caption(
            "Select this page from MAIN MENU to open it."
        )
        del st.session_state.home_navigation


# ==================================================
# MANAGER DASHBOARD
# ==================================================

elif page == "👨‍💼 Manager Dashboard":

    st.subheader("👨‍💼 Manager Control Panel")

    st.write("Welcome to your store management area!")

    if not st.session_state.manager_login:

        st.markdown("""
        <div class="section-card">
            <h3>🔐 Manager Login</h3>
            <p>Login to manage your store's special offers.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("manager_login_form"):

            userid = st.text_input(
                "📧 Manager User ID",
                placeholder="Enter your User ID"
            )

            password = st.text_input(
                "🔑 Manager Password",
                type="password",
                placeholder="Enter your password"
            )

            login = st.form_submit_button(
                "🚀 Login as Manager",
                use_container_width=True
            )

            if login:

                if (
                    userid == manager_userid_d
                    and password == manager_password_d
                ):

                    st.session_state.manager_login = True

                    st.success("Welcome Manager! Login successful 🎉")
                    st.balloons()
                    st.rerun()

                else:
                    st.error("❌ Invalid Manager User ID or Password!")

    else:

        st.success("🎉 Welcome back, Manager!")

        st.markdown("### 🎯 Manage Today's Special Offer")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Current Discount",
                f"{st.session_state.offer}%"
            )

        with col2:
            st.metric(
                "Products in Current Bill",
                len(st.session_state.products)
            )

        st.divider()

        with st.form("manager_offer_form"):

            offer = st.number_input(
                "🎁 Set Discount Percentage (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(st.session_state.offer),
                step=1.0
            )

            update = st.form_submit_button(
                "💾 Update Special Offer",
                use_container_width=True
            )

            if update:

                st.session_state.offer = offer

                st.success(
                    f"🎉 Today's offer updated to {offer}%!"
                )

                st.rerun()

        st.info(
            "💡 The updated discount will be applied "
            "to the cashier's current bill."
        )

        if st.button("🚪 Manager Logout", use_container_width=True):

            st.session_state.manager_login = False
            st.rerun()


# ==================================================
# CASHIER DASHBOARD
# ==================================================

elif page == "🧾 Cashier Dashboard":

    st.subheader("🧾 Cashier Billing Counter")

    st.write("Let's make shopping easy and enjoyable! 🛍️")

    if not st.session_state.cashier_login:

        st.markdown("""
        <div class="section-card">
            <h3>🔐 Cashier Login</h3>
            <p>Login to start creating customer bills.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("cashier_login_form"):

            userid = st.text_input(
                "📧 Cashier User ID",
                placeholder="Enter your User ID"
            )

            password = st.text_input(
                "🔑 Cashier Password",
                type="password",
                placeholder="Enter your password"
            )

            login = st.form_submit_button(
                "🚀 Login as Cashier",
                use_container_width=True
            )

            if login:

                if (
                    userid == cashier_userid_d
                    and password == cashier_password_d
                ):

                    st.session_state.cashier_login = True

                    st.success("Welcome Cashier! Login successful 🎉")
                    st.balloons()
                    st.rerun()

                else:
                    st.error("❌ Invalid Cashier User ID or Password!")

    else:

        st.success("🛒 Welcome Cashier! Ready to serve customers?")

        st.markdown("### 🎯 Today's Store Offer")

        st.info(
            f"🎁 Customers get {st.session_state.offer}% discount "
            "on their total bill!"
        )

        # ------------------------------------------
        # PRODUCT ENTRY
        # ------------------------------------------

        st.divider()

        st.markdown("### ➕ Add Products to Shopping Cart")

        with st.form("add_product_form"):

            col1, col2, col3 = st.columns(3)

            with col1:
                product_name = st.text_input(
                    "📦 Product Name",
                    placeholder="e.g. Rice"
                )

            with col2:
                product_price = st.number_input(
                    "💰 Product Price (₹)",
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
                "🛒 Add to Shopping Cart",
                use_container_width=True
            )

            if add_product:

                if product_name.strip():

                    product_total = product_price * quantity

                    st.session_state.products.append({
                        "ID": st.session_state.next_id,
                        "Product": product_name.strip(),
                        "Price": product_price,
                        "Quantity": quantity,
                        "Total": product_total
                    })

                    st.session_state.next_id += 1

                    st.toast(
                        f"{product_name} added successfully! 🎉"
                    )

                    st.rerun()

                else:
                    st.warning("⚠️ Please enter a product name.")

        # ------------------------------------------
        # SHOPPING CART
        # ------------------------------------------

        st.divider()

        st.markdown("### 🛍️ Your Shopping Cart")

        if st.session_state.products:

            df = pd.DataFrame(st.session_state.products)

            st.dataframe(
                df.drop(columns=["ID"]),
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Price": st.column_config.NumberColumn(
                        "Price (₹)",
                        format="₹%.2f"
                    ),
                    "Total": st.column_config.NumberColumn(
                        "Total (₹)",
                        format="₹%.2f"
                    )
                }
            )

            st.markdown("#### 🗑️ Remove a Product")

            product_ids = [
                item["ID"] for item in st.session_state.products
            ]

            selected_id = st.selectbox(
                "Select a product",
                product_ids,
                format_func=lambda product_id: next(
                    f"{item['Product']} - Qty: {item['Quantity']}"
                    for item in st.session_state.products
                    if item["ID"] == product_id
                ),
                key=f"remove_product_{st.session_state.next_id}"
            )

            if st.button("❌ Remove Selected Product"):

                st.session_state.products = [
                    item for item in st.session_state.products
                    if item["ID"] != selected_id
                ]

                st.toast("Product removed from cart!")
                st.rerun()

            # --------------------------------------
            # BILL CALCULATION
            # --------------------------------------

            total_mrp, discount_amount, final_amount = get_bill_summary()

            st.divider()

            st.markdown("### 💰 Final Bill Summary")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "🛍️ Total MRP",
                    f"₹{total_mrp:.2f}"
                )

            with col2:
                st.metric(
                    f"🎯 Discount ({st.session_state.offer}%)",
                    f"-₹{discount_amount:.2f}"
                )

            with col3:
                st.metric(
                    "💳 Amount to Pay",
                    f"₹{final_amount:.2f}"
                )

            st.markdown(
                f"""
                <div class="main-header">
                    <h2>🎉 THANK YOU FOR SHOPPING!</h2>
                    <h1>₹{final_amount:.2f}</h1>
                    <p>Customer's Final Payable Amount</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            # --------------------------------------
            # DOWNLOAD INVOICE
            # --------------------------------------

            st.markdown("### 🧾 Customer Invoice")

            invoice = f"""
SMART BILLING SYSTEM
================================
Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}

PRODUCT DETAILS
--------------------------------
"""

            for item in st.session_state.products:

                invoice += (
                    f"\n{item['Product']}"
                    f"\nPrice: Rs. {item['Price']:.2f}"
                    f"\nQuantity: {item['Quantity']}"
                    f"\nTotal: Rs. {item['Total']:.2f}\n"
                )

            invoice += f"""
================================
Total MRP: Rs. {total_mrp:.2f}
Discount: {st.session_state.offer}%
Discount Amount: Rs. {discount_amount:.2f}
--------------------------------
FINAL AMOUNT: Rs. {final_amount:.2f}
================================

Thank you for shopping with us!
Visit Again!
"""

            st.download_button(
                label="📥 Download Customer Invoice",
                data=invoice,
                file_name="customer_invoice.txt",
                mime="text/plain",
                use_container_width=True
            )

            # --------------------------------------
            # CLEAR BILL
            # --------------------------------------

            if st.button(
                "🗑️ Clear Entire Shopping Cart",
                use_container_width=True
            ):

                st.session_state.products = []

                st.toast("Shopping cart cleared!")
                st.rerun()

        else:

            st.markdown("""
            <div class="section-card" style="text-align:center;">
                <h1>🛒</h1>
                <h3>Your Shopping Cart is Empty!</h3>
                <p>Start adding products to create a new bill.</p>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        if st.button("🚪 Cashier Logout", use_container_width=True):

            st.session_state.cashier_login = False
            st.rerun()


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    🛒 <b>SMART BILLING POS</b><br>
    Made with ❤️ using Python & Streamlit<br>
    © 2026 | All Rights Reserved
</div>
""", unsafe_allow_html=True)
