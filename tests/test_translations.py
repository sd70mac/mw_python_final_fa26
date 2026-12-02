import unittest

from translations import (
    LANGUAGE_LABELS,
    format_menu_item,
    format_order_item,
    menu_category_name,
    ui_text,
)


class TranslationTests(unittest.TestCase):
    def test_language_picker_marks_spanish_as_beta(self):
        self.assertEqual(LANGUAGE_LABELS["Español"], "Español (Beta)")

    def test_menu_translation_preserves_the_backend_item_value_and_price(self):
        self.assertEqual(
            format_menu_item("Mince Pie ($12)", "Español"),
            "Mince Pie (pastel de frutas y especias) — $12.00",
        )

    def test_category_translation_uses_the_display_language(self):
        self.assertEqual(menu_category_name("OTHER DESSERTS", "Español"), "Otros postres")
        self.assertEqual(menu_category_name("OTHER DESSERTS", "English"), "Other Desserts")

    def test_order_addons_are_translated_for_display(self):
        self.assertEqual(
            format_order_item(
                {
                    "category": "DRINKS",
                    "item": "Tea ($2)",
                    "addons": ["milk", "sugar"],
                },
                "Español",
            ),
            "Té con leche y azúcar",
        )

    def test_name_is_explicitly_required_in_both_languages(self):
        self.assertEqual(ui_text("your_name", "English"), "Your name (required)")
        self.assertEqual(ui_text("your_name", "Español"), "Tu nombre (obligatorio)")

    def test_allergy_notes_label_includes_other(self):
        self.assertEqual(
            ui_text("allergy_notes", "English"),
            "Allergy or other order notes (optional)",
        )


if __name__ == "__main__":
    unittest.main()
