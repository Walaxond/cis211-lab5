import streamlit as st

st.set_page_config(page_title="Bright Bakery Order Calculator", layout="wide")

# Supplied data: keep these products, prices and sample counts unchanged.
menu = {
"cupcake": 3.75,
"cookie": 2.00,
"muffin": 2.75,
"scone": 3.25,
"brownie": 3.00,
}

sample_sales = {
"Product": ["cupcake", "cookie", "muffin", "scone", "brownie"],
"Units sold": [18, 30, 12, 15, 22],
}

# TODO 1: Apply a 10% discount when the original item subtotal is $50.00 or more
def apply_discount(subtotal):
    if subtotal >= 50.00:
            return round(subtotal * 0.90, 2)
         return subtotal

# TODO 2: Charge $5.99 delivery unless the original item subtotal is $35.00 or more
def shipping_fee(subtotal):
    if subtotal >= 35.00:
        return 0.0
    return 5.99

st.title("Bright Bakery Interactive Order Calculator")
st.write("A class practice app that calculates a quote.")

# TODO 3: Sidebar input controls for the customer's quote
with st.sidebar:
    st.header("Order options")
    customer_name = st.text_input("Customer name or nickname")
    product = st.selectbox("Product", options=list(menu.keys()))
    quantity = st.number_input("Quantity", min_value=1, max_value=30, value=1, step=1)
    fulfillment = st.selectbox("Fulfillment", options=["Pickup", "Delivery"])
    show_chart = st.checkbox("Show sample sales chart", value=True)

# TODO 4: Compute quote amounts in the required sequence
unit_price = menu[product]
subtotal = unit_price * quantity
discounted_subtotal = apply_discount(subtotal)
discount_amount = round(subtotal - discounted_subtotal, 2)

# Pickup orders always have a $0.00 delivery fee regardless of subtotal
if fulfillment == "Pickup":
    delivery_fee = 0.0
else:
    delivery_fee = shipping_fee(subtotal)

final_total = round(discounted_subtotal + delivery_fee, 2)

# TODO 5: Two-column layout displaying order details and calculated totals
st.header("Current quote")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Order details")
    st.write(f"**Selected product:** {product}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Unit price:** ${unit_price:.2f}")
    st.write(f"**Fulfillment:** {fulfillment}")

with col2:
    st.subheader("Amounts")
    st.write(f"**Original item subtotal:** ${subtotal:.2f}")
    st.write(f"**Discount amount:** ${discount_amount:.2f}")
    st.write(f"**Delivery fee:** ${delivery_fee:.2f}")
    st.metric(label="Final total", value=f"${final_total:.2f}")

# TODO 7: Validation button placed outside the two-column block
if st.button("Check quote"):
    if customer_name.strip() == "":
        st.warning("Please enter a customer name or nickname before checking your quote.")
else:
        st.success(
f"Quote checked for {customer_name.strip()}! "
"(Note: This practice app does not save an order or take a payment.)"
)

st.divider()

# TODO 6: Menu display table and optional sample sales bar chart
st.header("Bakery Menu")
menu_table = {
"Product": list(menu.keys()),
"Price ($)": [f"${price:.2f}" for price in menu.values()],
}
st.dataframe(menu_table, hide_index=True)

if show_chart:
        st.header("Sample sales")
        st.caption("Note: These numbers are fictional sample data and are unaffected by your quote.")
        st.bar_chart(data=sample_sales, x="Product", y="Units sold", sort=False)

