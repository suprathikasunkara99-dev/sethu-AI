
import streamlit as st

st.set_page_config(
    page_title="SwiftFit - Sports Store",
    page_icon="👟",
    layout="wide"
)

# Product catalogue
products = [
    {"id": 1, "name": "Air Runner Shoes", "category": "Shoes", "price": 4999, "image": "👟"},
    {"id": 2, "name": "Street Flex Sneakers", "category": "Shoes", "price": 3499, "image": "👟"},
    {"id": 3, "name": "Sports T-Shirt", "category": "Clothing", "price": 1299, "image": "👕"},
    {"id": 4, "name": "Running Jacket", "category": "Clothing", "price": 2999, "image": "🧥"},
    {"id": 5, "name": "Training Shorts", "category": "Clothing", "price": 999, "image": "🩳"},
    {"id": 6, "name": "Sports Backpack", "category": "Accessories", "price": 1999, "image": "🎒"},
    {"id": 7, "name": "Fitness Cap", "category": "Accessories", "price": 799, "image": "🧢"},
    {"id": 8, "name": "Sports Socks", "category": "Accessories", "price": 399, "image": "🧦"}
]

# Initialize cart
if "cart" not in st.session_state:
    st.session_state.cart = {}

if "order" not in st.session_state:
    st.session_state.order = None

st.title("👟 SWIFTFIT")
st.caption("Sportswear | Shoes | Accessories")

st.markdown("---")

# Navigation
page = st.radio(
    "Navigate",
    ["Shop", "Shopping Cart", "Customer Support"],
    horizontal=True
)

# SHOP PAGE
if page == "Shop":

    st.header("Discover Your Style")
    st.write("Find your perfect sportswear and accessories.")

    search = st.text_input("Search products")

    category = st.selectbox(
        "Select Category",
        ["All", "Shoes", "Clothing", "Accessories"]
    )

    filtered_products = []

    for product in products:
        if category != "All" and product["category"] != category:
            continue

        if search.lower() not in product["name"].lower():
            continue

        filtered_products.append(product)

    st.subheader("Our Products")

    if not filtered_products:
        st.info("No matching products found.")

    cols = st.columns(4)

    for index, product in enumerate(filtered_products):
        with cols[index % 4]:
            st.markdown(f"### {product['image']}")
            st.subheader(product["name"])
            st.write(product["category"])
            st.write(f"₹{product['price']:,}")

            if st.button(
                "Add to Cart",
                key=f"add_{product['id']}"
            ):
                product_id = product["id"]

                st.session_state.cart[product_id] = (
                    st.session_state.cart.get(product_id, 0) + 1
                )

                st.success("Added to cart!")

    # Simple recommendation demonstration
    st.markdown("---")
    st.subheader("Recommended Products")

    st.write(
        "Explore popular sportswear products selected "
        "from our catalogue."
    )

    for product in products[:3]:
        st.write(f"{product['image']} {product['name']} - ₹{product['price']:,}")


# CART PAGE
elif page == "Shopping Cart":

    st.header("🛒 Your Shopping Cart")

    if not st.session_state.cart:
        st.info("Your shopping cart is empty.")

    else:
        total = 0

        for product_id in list(st.session_state.cart.keys()):

            product = next(
                p for p in products if p["id"] == product_id
            )

            quantity = st.session_state.cart[product_id]

            st.write(
                f"**{product['name']}** - ₹{product['price']:,}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.write(f"Quantity: {quantity}")

            with col2:
                if st.button("Add +1", key=f"plus_{product_id}"):
                    st.session_state.cart[product_id] += 1
                    st.rerun()

            with col3:
                if st.button("Remove", key=f"remove_{product_id}"):
                    del st.session_state.cart[product_id]
                    st.rerun()

            total += product["price"] * quantity

        st.markdown("---")
        st.subheader(f"Total Amount: ₹{total:,}")

        if st.button("Place Demo Order", type="primary"):
            st.session_state.order = {
                "total": total,
                "items": len(st.session_state.cart)
            }

            st.session_state.cart = {}
            st.success("Order placed successfully!")
            st.balloons()

        if st.session_state.order:
            st.subheader("Order Confirmation")
            st.write(
                f"Items ordered: {st.session_state.order['items']}"
            )
            st.write(
                f"Order amount: ₹{st.session_state.order['total']:,}"
            )
            st.info("This is a simulated checkout. No real payment was made.")


# CUSTOMER SUPPORT PAGE
elif page == "Customer Support":

    st.header("💬 Customer Support")

    question = st.selectbox(
        "How can we help you?",
        [
            "How can I place an order?",
            "How can I add products to cart?",
            "How can I remove a product?",
            "How does checkout work?",
            "How can I find products?"
        ]
    )

    answers = {
        "How can I place an order?":
            "Choose a product, add it to your cart and visit Shopping Cart.",

        "How can I add products to cart?":
            "Visit Shop and click Add to Cart.",

        "How can I remove a product?":
            "Open Shopping Cart and click Remove.",

        "How does checkout work?":
            "Click Place Demo Order to simulate an order confirmation.",

        "How can I find products?":
            "Use the search bar and category filter on the Shop page."
    }

    st.info(answers[question])

    st.write("Our automated support demonstration is available anytime.")

st.markdown("---")
st.caption("SwiftFit E-commerce Demo | Educational Project")
