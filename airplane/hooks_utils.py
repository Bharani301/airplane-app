import frappe

def on_flight_update(doc, method):
    if not doc.flags.get("gate_number_changed") and not doc.is_new():
        old_doc = doc.get_doc_before_save()
        if old_doc and old_doc.gate_number != doc.gate_number:
            doc.flags["gate_number_changed"] = True

    if doc.flags.get("gate_number_changed") or (doc.is_new() and doc.gate_number):
        frappe.enqueue(
            "airplane.tasks.update_gate_number_in_tickets",
            queue="short",
            flight_name=doc.name,
        )
