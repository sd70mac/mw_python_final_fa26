"""English and Spanish text used by the Streamlit ordering page."""

from restaurant import menu_item_details


LANGUAGES = ("English", "Español")
LANGUAGE_LABELS = {"English": "English", "Español": "Español (Beta)"}

UI_TEXT = {
    "English": {
        "page_title": "Pie in the Sky Ordering Kiosk",
        "tagline": "A neighborhood restaurant in Woodstock, Illinois",
        "language": "Language / Idioma",
        "switch_to_dark": "Switch to dark mode",
        "switch_to_light": "Switch to light mode",
        "your_name": "Your name (required)",
        "view_menu": "View Menu",
        "choose_items": "Choose Items",
        "clear_order": "Clear order",
        "full_order": "Full Order",
        "no_items": "No items selected yet.",
        "price_not_set": "price not set",
        "quantity": "{item} quantity",
        "add_milk": "Add milk to {item}",
        "add_sugar": "Add sugar to {item}",
        "allergy_notes": "Allergy or other order notes (optional)",
        "allergy_notes_help": (
            "List allergies or other instructions. Contact the restaurant to "
            "confirm whether an allergy can be accommodated."
        ),
        "subtotal": "Subtotal:",
        "sales_tax": "Woodstock, Illinois Sales Tax:",
        "total": "Total:",
        "unpriced_items": "Some selected items do not have a price yet: {items}.",
        "unpriced_warning": "Add prices to the menu before placing this order.",
        "place_order": "Place Order",
        "order_received": "Order received. Your order number is {number}.",
        "order_error": "Could not place order: {error}",
        "popular_orders": "Popular Orders",
        "popular_orders_description": (
            "Customer order details are private to the restaurant; only "
            "anonymized item combinations are shown here."
        ),
        "no_popular_orders": "No popular orders yet.",
        "order_singular": "order",
        "order_plural": "orders",
        "contact": "Contact",
        "telephone": "Telephone",
        "email": "Email",
        "milk": "milk",
        "sugar": "sugar",
        "with": "with",
        "each": "each",
        "customer_name_error": "Configure SUPABASE_URL and SUPABASE_SECRET_KEY in Streamlit secrets.",
        "invalid_supabase": "Invalid Supabase configuration: {error}",
        "menu_error": "Could not load the menu: {error}",
        "orders_error": "Could not load recent orders: {error}",
    },
    "Español": {
        "page_title": "Quiosco de pedidos de Pie in the Sky",
        "tagline": "Un restaurante de barrio en Woodstock, Illinois",
        "language": "Language / Idioma",
        "switch_to_dark": "Cambiar a modo oscuro",
        "switch_to_light": "Cambiar a modo claro",
        "your_name": "Tu nombre (obligatorio)",
        "view_menu": "Ver menú",
        "choose_items": "Seleccionar artículos",
        "clear_order": "Vaciar pedido",
        "full_order": "Pedido completo",
        "no_items": "Aún no has seleccionado artículos.",
        "price_not_set": "precio no disponible",
        "quantity": "Cantidad de {item}",
        "add_milk": "Añadir leche a {item}",
        "add_sugar": "Añadir azúcar a {item}",
        "allergy_notes": "Notas sobre alergias u otras instrucciones (opcional)",
        "allergy_notes_help": (
            "Indica alergias u otras instrucciones. Comunícate con el "
            "restaurante para confirmar si se puede atender una alergia."
        ),
        "subtotal": "Subtotal:",
        "sales_tax": "Impuesto sobre las ventas en Woodstock, Illinois:",
        "total": "Total:",
        "unpriced_items": "Algunos artículos seleccionados no tienen precio: {items}.",
        "unpriced_warning": "Añade los precios al menú antes de realizar el pedido.",
        "place_order": "Realizar pedido",
        "order_received": "Pedido recibido. Tu número de pedido es {number}.",
        "order_error": "No se pudo realizar el pedido: {error}",
        "popular_orders": "Pedidos populares",
        "popular_orders_description": (
            "Los detalles de los pedidos de los clientes son privados para el "
            "restaurante; aquí solo se muestran combinaciones de artículos de "
            "forma anónima."
        ),
        "no_popular_orders": "Todavía no hay pedidos populares.",
        "order_singular": "pedido",
        "order_plural": "pedidos",
        "contact": "Contacto",
        "telephone": "Teléfono",
        "email": "Correo electrónico",
        "milk": "leche",
        "sugar": "azúcar",
        "with": "con",
        "each": "cada uno",
        "customer_name_error": "Configura SUPABASE_URL y SUPABASE_SECRET_KEY en los secretos de Streamlit.",
        "invalid_supabase": "La configuración de Supabase no es válida: {error}",
        "menu_error": "No se pudo cargar el menú: {error}",
        "orders_error": "No se pudieron cargar los pedidos recientes: {error}",
    },
}

CATEGORY_NAMES_ES = {
    "pies": "Pasteles",
    "appetizers": "Aperitivos",
    "other entrees": "Otros platos principales",
    "drinks": "Bebidas",
    "sandwiches": "Sándwiches",
    "soups": "Sopas",
    "pastas": "Pastas",
    "other desserts": "Otros postres",
}

MENU_ITEMS_ES = {
    "Mince Pie": "Mince Pie (pastel de frutas y especias)",
    "Custard": "Custard (pastel de crema)",
    "Shepherds'": "Shepherd’s (pastel de carne)",
    "Chicken": "Pollo",
    "Beef": "Ternera",
    "Pork": "Cerdo",
    "Wild": "Wild (silvestre)",
    "Fish": "Pescado",
    "Redberry": "Redberry (frutos rojos)",
    "Apple": "Manzana",
    "Blueberry": "Arándanos",
    "Admiral": "Admiral",
    "Garden": "Garden (vegetales)",
    "Wilder": "Wilder",
    "Summer": "Summer",
    "Mud": "Mud (chocolate)",
    "Turkey Pot Pie": "Pastel de pavo",
    "Chicken Pot Pie": "Pastel de pollo",
    "Quiche": "Quiche",
    "Bread": "Pan",
    "Tarts": "Tartaletas",
    "Crackers": "Galletas saladas",
    "Cornish Pasty": "Cornish Pasty (empanada de carne)",
    "Bierock": "Bierock (empanada de carne y col)",
    "Lemonade": "Limonada",
    "Tea": "Té",
    "Coffee": "Café",
    "Coca-Cola": "Coca-Cola",
    "Pepsi": "Pepsi",
    "7-Up": "7-Up",
    "Dr. Pepper": "Dr. Pepper",
    "Root Beer": "Root Beer (refresco de raíz)",
    "Sprite": "Sprite",
    "Fanta": "Fanta",
    "Chocolate Milk": "Leche con chocolate",
    "Decaf": "Descafeinado",
    "Water": "Agua",
    "Ham and Cheese": "Jamón y queso",
    "Chicken Salad": "Ensalada de pollo",
    "Tuna Salad": "Ensalada de atún",
    "Bacon Lettuce Tomato": "Tocino, lechuga y tomate",
    "Ham without Cheese": "Jamón sin queso",
    "Turkey with Cheese": "Pavo con queso",
    "Turkey without Cheese": "Pavo sin queso",
    "Chicken with Cheese": "Pollo con queso",
    "Chicken without Cheese": "Pollo sin queso",
    "Hamburger with Cheese": "Hamburguesa con queso",
    "Hamburger without Cheese": "Hamburguesa sin queso",
    "Peanut Butter and Jelly": "Sándwich de mantequilla de maní y mermelada",
    "Minestrone Soup": "Sopa minestrone",
    "Tomato Soup": "Sopa de tomate",
    "Cheddar Potato": "Sopa de papa con queso cheddar",
    "Split Pea Soup": "Sopa de guisantes partidos",
    "Chicken Soup": "Sopa de pollo",
    "Fettuccine Bolognese": "Fettuccine a la boloñesa",
    "Pasta Primavera": "Pasta primavera",
    "Fettuccine with Marinara Sauce": "Fettuccine con salsa marinara",
    "Fettuccine with Marinara Sauce and Meatballs": (
        "Fettuccine con salsa marinara y albóndigas"
    ),
    "Fettuccine with White Sauce": "Fettuccine con salsa blanca",
    "Vanilla Ice Cream": "Helado de vainilla",
    "Mint Ice Cream": "Helado de menta",
    "Baked Alaska": "Baked Alaska",
    "Brownie": "Brownie",
    "Cheesecake": "Pastel de queso (cheesecake)",
}


def ui_text(key, language):
    return UI_TEXT[language][key]


def menu_category_name(category, language):
    if language == "Español":
        return CATEGORY_NAMES_ES.get(category.casefold(), category.title())
    return category.title()


def menu_item_name(name, language):
    if language == "Español":
        return MENU_ITEMS_ES.get(name, name)
    return name


def format_menu_item(item, language):
    name, price = menu_item_details(item)
    name = menu_item_name(name, language)
    if price is None:
        return f"{name} — {ui_text('price_not_set', language)}"
    return f"{name} — ${price:.2f}"


def format_order_item(item, language):
    name, _ = menu_item_details(item["item"])
    name = menu_item_name(name, language)
    addons = item.get("addons", [])
    if addons:
        addon_names = [ui_text(addon, language) for addon in addons]
        joiner = " y " if language == "Español" else " and "
        name = (
            f"{name} {ui_text('with', language)} "
            f"{joiner.join(addon_names)}"
        )
    return name
