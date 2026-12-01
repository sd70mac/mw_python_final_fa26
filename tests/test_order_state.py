import unittest

from order_state import clear_order_widgets, queue_order_reset


class OrderStateTests(unittest.TestCase):
    def test_reset_is_queued_then_clears_order_widgets_only(self):
        state = {
            "dark_mode": True,
            "language": "Español",
            "customer_name": "Casey",
            "order_cart": [{"category": "PIES", "item": "Apple ($12)"}],
            "selected_PIES": ["Apple ($12)"],
            "quantity_PIES_Apple ($12)": 2,
            "milk_DRINKS_Tea ($2)": True,
            "order_notes": "Peanut allergy",
        }

        queue_order_reset(state)
        self.assertTrue(state["reset_order_widgets"])

        if state.pop("reset_order_widgets", False):
            clear_order_widgets(state)

        self.assertEqual(state["order_cart"], [])
        self.assertNotIn("selected_PIES", state)
        self.assertNotIn("quantity_PIES_Apple ($12)", state)
        self.assertNotIn("milk_DRINKS_Tea ($2)", state)
        self.assertNotIn("order_notes", state)
        self.assertEqual(state["customer_name"], "Casey")
        self.assertEqual(state["language"], "Español")
        self.assertTrue(state["dark_mode"])


if __name__ == "__main__":
    unittest.main()
