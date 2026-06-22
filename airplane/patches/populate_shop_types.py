import frappe

def execute():
    shop_types = ["Stall", "Walk-through", "Normal"]
    for shop_type in shop_types:
        if not frappe.db.exists("Shop Type", shop_type):
            doc = frappe.get_doc({
                "doctype": "Shop Type",
                "shop_type_name": shop_type,
                "enabled": 1
            })
            doc.insert()
