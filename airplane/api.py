import frappe

@frappe.whitelist()
def get_shops(airport=None):
    filters = {}
    if airport:
        filters["airport"] = airport
    shops = frappe.get_all(
        "Shop",
        filters=filters,
        fields=["name", "shop_number", "shop_name", "airport", "shop_type", "status", "rent_amount", "area"]
    )
    return shops

@frappe.whitelist()
def get_shop_details(shop_name):
    shop = frappe.get_doc("Shop", shop_name)
    return shop

@frappe.whitelist()
def get_airport_shop_stats(airport):
    total = frappe.db.count("Shop", {"airport": airport})
    available = frappe.db.count("Shop", {"airport": airport, "status": "Available"})
    occupied = frappe.db.count("Shop", {"airport": airport, "status": "Occupied"})
    return {
        "total": total,
        "available": available,
        "occupied": occupied
    }
