import frappe
from frappe.model.document import Document

class Shop(Document):
    def validate(self):
        self.update_outstanding_amount()

    def update_outstanding_amount(self):
        total_payments = frappe.db.get_value(
            "Rent Payment",
            {"shop": self.name, "docstatus": 1},
            "sum(amount)"
        ) or 0
        self.total_paid = total_payments
        self.outstanding_amount = (self.rent_amount or 0) - total_payments
