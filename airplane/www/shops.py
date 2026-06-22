import frappe

def get_context(context):
    context.shops = frappe.get_all(
        "Shop",
        fields=["name", "shop_number", "shop_name", "airport", "shop_type", "status", "rent_amount", "area"]
    )
