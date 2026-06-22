import frappe

def execute(filters=None):

    columns = [
        {
            "label": "Airline",
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 200,
        },
        {
            "label": "Revenue",
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]

    data = []
    total_revenue = 0

    airlines = frappe.get_all("Airline", fields=["name"])

    for airline in airlines:

        revenue = 0

        airplanes = frappe.get_all(
            "Airplane",
            filters={"airline": airline.name},
            fields=["name"]
        )

        for airplane in airplanes:

            flights = frappe.get_all(
                "Airplane Flight",
                filters={"airplane": airplane.name},
                fields=["name"]
            )

            for flight in flights:

                tickets = frappe.get_all(
                    "Airplane Ticket",
                    filters={
                        "flight": flight.name,
                        "docstatus": 1
                    },
                    fields=["total_amount"]
                )

                revenue += sum(
                    ticket.total_amount or 0
                    for ticket in tickets
                )

        total_revenue += revenue

        data.append({
            "airline": airline.name,
            "revenue": revenue
        })

    chart = {
        "data": {
            "labels": [d["airline"] for d in data],
            "datasets": [{
                "values": [d["revenue"] for d in data]
            }]
        },
        "type": "donut"
    }

    report_summary = [{
        "label": "Total Revenue",
        "value": total_revenue,
        "indicator": "Green",
        "datatype": "Currency"
    }]

    return columns, data, None, chart, report_summary