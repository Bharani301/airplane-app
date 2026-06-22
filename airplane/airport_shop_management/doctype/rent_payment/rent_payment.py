import frappe
from frappe.model.document import Document

class RentPayment(Document):
    def on_submit(self):
        self.set_receipt_number()
        self.update_shop_outstanding()

    def set_receipt_number(self):
        self.db_set("receipt_number", f"REC-{self.name}")

    def on_cancel(self):
        self.db_set("receipt_number", None)
        self.update_shop_outstanding()

    def update_shop_outstanding(self):
        shop = frappe.get_doc("Shop", self.shop)
        shop.update_outstanding_amount()
        shop.db_set("total_paid", shop.total_paid)
        shop.db_set("outstanding_amount", shop.outstanding_amount)
