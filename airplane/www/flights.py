import frappe

def get_context(context):
    context.flights = frappe.get_all(
        "Airplane Flight",
        filters={"is_published": 1},
        fields=[
            "name",
            "route",
            "source_airport",
            "destination_airport",
            "date_of_departure",
            "time_of_departure",
            "duration"
        ]
    )