import frappe
import random
from frappe.model.document import Document

class AirplaneTicket(Document):

    def before_insert(self):
        number = random.randint(1, 99)
        letter = random.choice(["A", "B", "C", "D", "E"])

        self.seat = f"{number}{letter}"

    def validate(self):

        # Total Amount Calculation
        add_on_total = sum(
            row.amount or 0
            for row in self.add_ons
        )

        self.total_amount = (self.flight_price or 0) + add_on_total

        # Capacity Validation
        flight = frappe.get_doc(
            "Airplane Flight",
            self.flight
        )

        airplane = frappe.get_doc(
            "Airplane",
            flight.airplane
        )

        booked_tickets = frappe.db.count(
            "Airplane Ticket",
            {
                "flight": self.flight
            }
        )

        if booked_tickets >= airplane.capacity:
            frappe.throw("Flight is fully booked")