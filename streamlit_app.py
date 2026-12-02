"""Streamlit ordering page for Pie in the Sky."""

from collections import Counter

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from api_client import configure_supabase, get_menu, get_orders, submit_order
from order_state import clear_order_widgets, queue_order_reset
from restaurant import calculate_order_total, menu_item_details
from translations import (
    LANGUAGES,
    LANGUAGE_LABELS,
    UI_TEXT,
    format_menu_item,
    format_order_item,
    menu_category_name,
    menu_item_name,
)


# CHANGE LOG - CLI ordering features moved into the existing API-backed page:
# - Uses Supabase for hosted orders and the local API for development.
# - Replaced the one-item-per-category form with quantity and drink add-on widgets.
# - Added itemized prices, tax calculation, and an order summary.
# - Added menu entries from the CLI project while preserving this repository's items.
# - Keeps customer order history private to the restaurant console.

BEVERAGES_WITH_ADDONS = {"tea", "coffee", "decaf"}


def schedule_order_reset():
    """Queue an order reset for the next Streamlit rerun."""
    queue_order_reset(st.session_state)


def selected_menu_items(menu, language):
    """Show category widgets and return item records, including quantities/add-ons."""
    text = UI_TEXT[language]
    selected_items = []
    for category, items in menu.items():
        selections = st.multiselect(
            menu_category_name(category, language),
            items,
            format_func=lambda item: format_menu_item(item, language),
            key=f"selected_{category}",
        )
        for item in selections:
            name, _ = menu_item_details(item)
            display_name = menu_item_name(name, language)
            quantity = st.number_input(
                text["quantity"].format(item=display_name),
                min_value=1,
                max_value=20,
                value=1,
                step=1,
                key=f"quantity_{category}_{item}",
            )
            addons = []
            if category.casefold() == "drinks" and name.casefold() in BEVERAGES_WITH_ADDONS:
                addon_columns = st.columns(2)
                if addon_columns[0].checkbox(
                    text["add_milk"].format(item=display_name),
                    key=f"milk_{category}_{item}",
                ):
                    addons.append("milk")
                if addon_columns[1].checkbox(
                    text["add_sugar"].format(item=display_name),
                    key=f"sugar_{category}_{item}",
                ):
                    addons.append("sugar")

            for _ in range(quantity):
                selected = {"category": category, "item": item}
                if addons:
                    selected["addons"] = addons
                selected_items.append(selected)
    return selected_items


def popular_order_summaries(orders, language):
    """Return the ten most frequent anonymized item combinations."""
    counts = Counter(
        tuple(sorted(format_order_item(item, language) for item in order["items"]))
        for order in orders
        if order.get("items")
    )
    return counts.most_common(10)


st.set_page_config(page_title="Pie in the Sky", page_icon="PI", layout="wide")
if "dark_mode" not in st.session_state:
    st.session_state["dark_mode"] = False
if "language" not in st.session_state:
    st.session_state["language"] = "English"
if "order_cart" not in st.session_state:
    st.session_state["order_cart"] = []

with st.sidebar:
    language = st.selectbox(
        UI_TEXT["English"]["language"],
        LANGUAGES,
        format_func=LANGUAGE_LABELS.__getitem__,
        key="language",
    )
    text = UI_TEXT[language]
    theme_label = text[
        "switch_to_light" if st.session_state["dark_mode"] else "switch_to_dark"
    ]
    if st.button(theme_label):
        st.session_state["dark_mode"] = not st.session_state["dark_mode"]

if st.session_state["dark_mode"]:
    st.markdown(
        """
        <style>
        .stApp {
            --background-color: #0e1117;
            --secondary-background-color: #262730;
            --text-color: #fafafa;
            --primary-color: #ff4b4b;
            color-scheme: dark;
            background-color: var(--background-color);
            color: var(--text-color);
        }
        [data-testid="stHeader"] {
            background-color: var(--background-color);
        }
        [data-testid="stSidebar"] {
            background-color: var(--secondary-background-color);
        }
        [data-testid="stSidebar"] .stButton button {
            background-color: #fafafa;
            border: 1px solid #fafafa;
            color: #262730 !important;
        }
        [data-testid="stSidebar"] .stButton button p,
        [data-testid="stSidebar"] .stButton button span,
        [data-testid="stSidebar"] .stButton button div {
            color: #262730 !important;
        }
        [data-testid="stSidebar"] .stButton button:hover,
        [data-testid="stSidebar"] .stButton button:focus,
        [data-testid="stSidebar"] .stButton button:active {
            background-color: #3a3d4a;
            border-color: #fafafa;
            color: #ffffff !important;
        }
        [data-testid="stSidebar"] .stButton button:hover p,
        [data-testid="stSidebar"] .stButton button:hover span,
        [data-testid="stSidebar"] .stButton button:focus p,
        [data-testid="stSidebar"] .stButton button:focus span,
        [data-testid="stSidebar"] .stButton button:active p,
        [data-testid="stSidebar"] .stButton button:active span {
            color: #ffffff !important;
        }
        .stApp,
        .stApp p,
        .stApp label,
        .stApp [data-testid="stWidgetLabel"],
        .stApp [data-testid="stCaptionContainer"],
        .stApp [data-testid="stMarkdownContainer"],
        .stApp [data-testid="stExpander"] summary,
        .stApp [data-testid="stSelectbox"] label,
        .stApp [data-testid="stTextInput"] label,
        .stApp [data-testid="stTextArea"] label,
        .stApp [data-testid="stNumberInput"] label,
        .stApp [data-testid="stMultiSelect"] label {
            color: #fafafa !important;
        }
        .stApp [data-testid="stCaptionContainer"] {
            opacity: 1;
        }
        .stApp [data-testid="stAlert"] p,
        .stApp [data-testid="stAlert"] label {
            color: inherit;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

st.title(text["page_title"])
st.caption(text["tagline"])

if st.session_state.pop("reset_order_widgets", False):
    clear_order_widgets(st.session_state)
if "last_order_id" in st.session_state:
    st.success(
        text["order_received"].format(number=st.session_state["last_order_id"])
    )

try:
    supabase_url = st.secrets["SUPABASE_URL"]
    supabase_secret_key = st.secrets["SUPABASE_SECRET_KEY"]
except StreamlitSecretNotFoundError:
    pass
except KeyError:
    st.error(text["customer_name_error"])
    st.stop()
else:
    try:
        configure_supabase(supabase_url, supabase_secret_key)
    except ValueError as error:
        st.error(text["invalid_supabase"].format(error=error))
        st.stop()

try:
    menu = get_menu()
except RuntimeError as error:
    st.error(text["menu_error"].format(error=error))
    st.stop()

try:
    recent_orders = get_orders()
except RuntimeError as error:
    st.error(text["orders_error"].format(error=error))
    recent_orders = []

customer_name = st.text_input(text["your_name"], value="", key="customer_name").strip()

with st.expander(text["view_menu"], expanded=False):
    for category, items in menu.items():
        st.write(f"**{menu_category_name(category, language)}**")
        for item in items:
            st.write(f"- {format_menu_item(item, language)}")

st.header(text["choose_items"])
st.button(text["clear_order"], on_click=schedule_order_reset)
st.session_state["order_cart"] = selected_menu_items(menu, language)
selected_items = st.session_state["order_cart"]

st.header(text["full_order"])
if selected_items:
    order_lines = Counter(
        (format_order_item(item, language), menu_item_details(item["item"])[1])
        for item in selected_items
    )
    for (name, unit_price), quantity in order_lines.items():
        if unit_price is None:
            price_text = text["price_not_set"]
        elif quantity > 1:
            price_text = (
                f"${unit_price:.2f} {text['each']} × {quantity} "
                f"= ${unit_price * quantity:.2f}"
            )
        else:
            price_text = f"${unit_price:.2f}"
        st.write(f"- {name} — {price_text}")
else:
    st.info(text["no_items"])

order_notes = st.text_area(
    text["allergy_notes"],
    key="order_notes",
    help=text["allergy_notes_help"],
).strip()
st.markdown(
    f"**{text['contact']}:** "
    f"{text['telephone']}: [555-0100](tel:5550100) · "
    f"{text['email']}: "
    "[pieinthesky@example.com](mailto:pieinthesky@example.com)"
)

subtotal, tax, grand_total, unpriced_items = calculate_order_total(selected_items)
st.write(f"**{text['subtotal']}** ${subtotal:.2f}")
st.write(f"**{text['sales_tax']}** 8.75%")
st.write(f"**{text['total']}** ${grand_total:.2f}")
if unpriced_items:
    st.warning(
        text["unpriced_items"].format(
            items=", ".join(
                sorted(
                    menu_item_name(menu_item_details(item)[0], language)
                    for item in set(unpriced_items)
                )
            )
        )
        + " "
        + text["unpriced_warning"]
    )

if st.button(
    text["place_order"],
    type="primary",
    disabled=not selected_items or bool(unpriced_items) or not customer_name,
):
    try:
        order = submit_order(customer_name, selected_items, order_notes)
    except (RuntimeError, ValueError) as error:
        st.error(text["order_error"].format(error=error))
    else:
        st.session_state["last_order_id"] = order["order_id"][:8]
        st.session_state["reset_order_widgets"] = True
        st.rerun()

st.header(text["popular_orders"])
st.caption(text["popular_orders_description"])
popular_orders = popular_order_summaries(recent_orders, language)
if not popular_orders:
    st.caption(text["no_popular_orders"])
for items, count in popular_orders:
    order_word = text["order_singular"] if count == 1 else text["order_plural"]
    st.write(f"- {', '.join(items)} ({count} {order_word})")
