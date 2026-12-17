import streamlit as st

menu = {
    "cupcake": 3.75,
    "cookie": 2.00,
    "muffin": 2.75,
    "scone": 3.25,
    "brownie": 3.00,
}

sample_sales = {
    "Product": ["cupcake", "cookie", "muffin", "scone", "brownie"],
    "Units sold": [18, 30, 12, 10, 15],
}


def apply_discount(subtotal):
    """Return the remaining item subtotal after any eligible discount."""
    if subtotal >= 50.00:
        return round(subtotal * 0.90, 2)
    return subtotal


def shipping_fee(subtotal):
    """Return the Delivery fee, using the ORIGINAL item subtotal."""
    if subtotal >= 35.00:
        return 0.0
    return 5.99


st.title("Bright Bakery Interactive Order Calculator")
st.caption("A class practice app that calculates a quote.")

# Sidebar controls collect all quote inputs in one place so the main page
# stays focused on the live quote and reference data.
with st.sidebar:
    st.header("Order options")
    customer_name = st.text_input("Customer name or nickname", value="")
    product = st.selectbox("Product", list(menu.keys()))
    quantity = st.number_input("Quantity", min_value=1, max_value=30, value=1, step=1)
    fulfillment = st.selectbox("Fulfillment", ["Pickup", "Delivery"])
    show_chart = st.checkbox("Show sample sales chart", value=True)

# Calculate the quote using the original subtotal for both the discount
# and free-delivery thresholds, following the required rounding order.
unit_price = menu[product]
subtotal = round(unit_price * quantity, 2)
discounted_subtotal = apply_discount(subtotal)
discount_amount = round(subtotal - discounted_subtotal, 2)

# Pickup always bypasses shipping_fee so no delivery charge is applied.
if fulfillment == "Pickup":
    delivery_fee = 0.0
else:
    delivery_fee = shipping_fee(subtotal)

total = round(discounted_subtotal + delivery_fee, 2)

# Display the quote outside the Check quote button block so it stays
# visible and updates immediately whenever an input changes.
st.header("Current quote")
col1, col2 = st.columns(2)

with col1:
    st.write(f"**Product:** {product}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Unit price:** ${unit_price:.2f}")
    st.write(f"**Fulfillment:** {fulfillment}")

with col2:
    st.write(f"**Original subtotal:** ${subtotal:.2f}")
    st.write(f"**Discount:** ${discount_amount:.2f}")
    st.write(f"**Delivery fee:** ${delivery_fee:.2f}")
    st.metric("Final total", f"${total:.2f}")

# Check quote button validates the optional customer name without hiding
# or altering the live quote above.
if st.button("Check quote"):
    cleaned_name = customer_name.strip()
    if not cleaned_name:
        st.warning("Please enter a customer name or nickname to check the quote.")
    else:
        st.success(
            f"Quote checked for {cleaned_name}. Note: this practice app does not save orders or accept payment."
        )

# Build the menu table directly from the menu dictionary so displayed prices
# always stay in sync with the calculation logic.
st.subheader("Menu")
menu_table = {
    "Product": list(menu.keys()),
    "Price ($)": list(menu.values()),
}
st.dataframe(menu_table, hide_index=True)

# Keep the fictional sample-sales chart separate from the quote and toggleable.
if show_chart:
    st.subheader("Sample sales")
    st.caption("Fictional sample sales data for display practice only.")
    st.bar_chart(sample_sales, x="Product", y="Units sold", sort=False)
