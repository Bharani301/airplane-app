import frappe

def get_context(context):
    shop_name = frappe.form_dict.get("name")
    if not shop_name:
        frappe.local.flags.redirect_location = "/shops"
        raise frappe.Redirect
    context.shop = frappe.get_doc("Shop", shop_name)
