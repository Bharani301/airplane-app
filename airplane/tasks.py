import frappe

def update_gate_number_in_tickets(flight_name):
    flight = frappe.get_doc("Airplane Flight", flight_name)
    tickets = frappe.get_all("Airplane Ticket", filters={"flight": flight_name}, pluck="name")
    for ticket_name in tickets:
        frappe.db.set_value("Airplane Ticket", ticket_name, "gate_number", flight.gate_number)
    frappe.db.commit()

def send_rent_reminders():
    settings = frappe.get_single("Airport Shop Settings")
    if not settings.enable_rent_reminders:
        return

    shops = frappe.get_all(
        "Shop",
        filters={"status": "Occupied"},
        fields=["name", "shop_name", "tenant", "rent_amount"]
    )

    for shop in shops:
        if not shop.tenant:
            continue
        tenant = frappe.get_doc("Tenant", shop.tenant)
        if not tenant.email:
            continue
        frappe.sendmail(
            recipients=[tenant.email],
            subject=f"Rent Reminder for {shop.shop_name}",
            message=f"""
                Dear {tenant.tenant_name},<br><br>
                This is a reminder that rent of {shop.rent_amount} is due for
                shop {shop.shop_name} ({shop.name}).<br><br>
                Please make the payment at the earliest.<br><br>
                Regards,<br>
                Airport Authority
            """
        )
