"""Order-widget state helpers used by the Streamlit page."""


CART_WIDGET_PREFIXES = ("selected_", "quantity_", "milk_", "sugar_", "order_notes")


def queue_order_reset(session_state):
    """Defer clearing widget state until before the next render."""
    session_state["reset_order_widgets"] = True


def clear_order_widgets(session_state):
    """Clear order widgets and cart while preserving customer and app settings."""
    for key in list(session_state):
        if key.startswith(CART_WIDGET_PREFIXES):
            del session_state[key]
    session_state["order_cart"] = []
