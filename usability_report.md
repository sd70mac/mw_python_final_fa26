# Pie in the Sky Usability Report

## Persona Gallery

The following fictional personas were used to explore different needs. Their
pain points began as hypotheses; the testing results below distinguish observed
friction from issues that still need dedicated testing.

| Persona | Goal | Potential pain points |
|---|---|---|
| **Lucía Morales — Spanish-first family planner** | Order pies and drinks for a family gathering; Spanish is her first language. | English-only labels, unfamiliar item names, and difficulty understanding add-ons or the total. |
| **Thi — English learner** | Place a simple order independently with elementary-level English. | Long or unfamiliar wording, unclear selection steps, and uncertainty about whether an order succeeded. |
| **Pat Reynolds — Wants the simplest path** | Order one pie and a coffee without making unnecessary decisions. | Finding the menu, understanding the category controls, noticing quantity/add-on options, and distinguishing clearing from placing an order. |
| **Jordan Brooks — Repeat power user** | Quickly place a multi-item order for a group. | Re-entering frequent orders, managing quantities, and checking repeated items and drink add-ons. |
| **Evelyn Carter — Budget-conscious customer** | Keep the order within a firm spending limit. | Finding prices, understanding tax and final cost, and handling items without a listed price. |
| **Morgan Chen — Keyboard and screen-magnifier user** | Complete the order independently using keyboard navigation and magnification. | Focus order and visibility, readability when zoomed, heading navigation, and status messages that rely on visual appearance. |
| **Avery Jackson — Ingredient-conscious customer** | Check ingredients and communicate allergy information before ordering. | Missing ingredient/allergen details and no way to ask a question or add a note to the order. |

## Testing Results

An exploratory roleplay pass was performed on the live ordering page. No order
was submitted; the test page was reset afterward.

### Friction observed

- **Clear order became inconsistent:** after clearing, the summary showed no
  items and a `$0.00` total, while the pie and tea selections remained visible
  in their controls. This was the clearest functional issue.
- **Required-name cue was missing:** the Place Order button stayed disabled
  until a name was entered, but the name field did not explain that it was
  required.
- **English-only flow:** Spanish-first and beginner-English personas had no
  translated labels or guidance.
- **Allergy information was unsupported:** the menu did not provide ingredient
  or allergen details, and there was no notes field for the customer to alert
  the restaurant.
- **Navigation and wording could be clearer:** the menu was inside an expander,
  while item selection used separate category dropdowns. “Select all” in a
  category control could be surprising to a novice.
- **Repeat ordering was not available:** popular order combinations were
  displayed, but could not be selected to quickly reorder.

### Checks that passed, and limits

- A `$12` pie plus `$2` tea displayed a `$14` subtotal, `8.75%` sales tax, and
  `$15.23` total; the arithmetic was correct. Tax was shown as a rate rather
  than a dollar amount.
- Keyboard Space toggled the tea-milk checkbox.
- These were exploratory checks, not a full screen-reader, zoom, or
  accessibility audit.

## The Transformation

The follow-up code changes address the main observed friction:

- Clear order now resets the selected items, quantities, drink add-ons, and
  notes together, while preserving the customer name, language, and theme.
- The name field is explicitly marked required.
- An optional allergy/order notes field is saved through the local CSV/API and
  Supabase order paths.
- Placeholder contact links were added for **555-0100** and
  **pieinthesky@example.com**.
- English/Spanish UI and menu display translations were added. Spanish is
  labeled **Español (Beta)**; canonical English menu values remain unchanged
  when orders are stored.
- A Supabase migration adds the order-notes column.

No live order was used to validate persistence. The user reported seeing the
notes migration in the Supabase migrations dashboard. During a later check of
the hosted page, however, it returned a Supabase error stating that
`orders.notes` did not exist. Confirm that the migration is applied to the
same Supabase project used by the hosted app before treating hosted persistence
as verified.

### Before screenshot

Insert an archived capture of the original UI at
`screenshots/usability-before.png`. The original state cannot be recreated from
the updated app alone.

![Before: original Pie in the Sky ordering UI](screenshots/usability-before.png)

### After screenshot

Insert a capture of the updated UI at `screenshots/usability-after.png`. For a
production capture, first confirm the hosted app can read the migrated
`orders.notes` column.

![After: updated Pie in the Sky ordering UI](screenshots/usability-after.png)
