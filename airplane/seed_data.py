import frappe

def execute():
    airports = frappe.get_all("Airport", pluck="name")
    if not airports:
        print("Create at least one Airport first.")
        return

    shop_types = frappe.get_all("Shop Type", pluck="name")

    tenants_data = [
        {"tenant_name": "Global Retail Inc.", "email": "contact@globalretail.com"},
        {"tenant_name": "Cafe Blue Coffee", "email": "owner@cafeblue.com"},
        {"tenant_name": "TechGadgets Store", "email": "info@techgadgets.co"},
        {"tenant_name": "BookWorld", "email": "manager@bookworld.com"},
        {"tenant_name": "Fashion Hub", "email": "hello@fashionhub.com"},
    ]
    tenants = []
    for t in tenants_data:
        doc = frappe.get_doc({"doctype": "Tenant", **t})
        doc.insert()
        tenants.append(doc)
        print(f"Tenant: {doc.name}")

    shops_data = [
        {"shop_number": "A-101", "shop_name": "Duty Free Zone 1", "airport": airports[0], "shop_type": shop_types[0] if shop_types else None, "area": 250, "status": "Occupied", "tenant": tenants[0].name, "rent_amount": 15000, "contract_expiry_date": "2027-12-31"},
        {"shop_number": "A-102", "shop_name": "Java Cafe", "airport": airports[0], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 80, "status": "Occupied", "tenant": tenants[1].name, "rent_amount": 8000, "contract_expiry_date": "2026-09-30"},
        {"shop_number": "B-201", "shop_name": "Electronics World", "airport": airports[0], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 120, "status": "Occupied", "tenant": tenants[2].name, "rent_amount": 10000, "contract_expiry_date": "2027-06-30"},
        {"shop_number": "B-202", "shop_name": "Book Nook", "airport": airports[0], "shop_type": shop_types[0] if shop_types else None, "area": 60, "status": "Available"},
        {"shop_number": "C-301", "shop_name": "Fashion Boutique", "airport": airports[0], "shop_type": shop_types[1] if len(shop_types) > 1 else None, "area": 90, "status": "Occupied", "tenant": tenants[4].name, "rent_amount": 12000, "contract_expiry_date": "2026-12-31"},
        {"shop_number": "C-302", "shop_name": "Souvenir Shop", "airport": airports[0], "shop_type": shop_types[2] if len(shop_types) > 2 else None, "area": 70, "status": "Available"},
    ]
    shops = []
    for s in shops_data:
        doc = frappe.get_doc({"doctype": "Shop", **s})
        doc.insert()
        shops.append(doc)
        print(f"Shop: {doc.name} ({doc.status})")

    for shop in shops:
        if shop.status == "Occupied" and shop.rent_amount:
            for month_offset, month_name in enumerate(["January", "February", "March", "April", "May"]):
                rp = frappe.get_doc({
                    "doctype": "Rent Payment",
                    "shop": shop.name,
                    "tenant": shop.tenant,
                    "amount": shop.rent_amount,
                    "payment_date": f"2026-{month_offset+1:02d}-01",
                    "month": f"{month_name} 2026"
                })
                rp.insert()
                rp.submit()
                print(f"Rent Payment: {rp.name} for {shop.shop_name} - {month_name} 2026")

    leads_data = [
        {"shop": shops[3].name, "lead_name": "John Smith", "email": "john@email.com", "message": "Interested in renting this shop for a bakery"},
        {"shop": shops[5].name, "lead_name": "Alice Wong", "email": "alice@email.com", "message": "Looking to open a gift shop here"},
        {"shop": shops[3].name, "lead_name": "Bob Miller", "email": "bob@email.com", "message": "Please share rental terms"},
    ]
    for lead in leads_data:
        doc = frappe.get_doc({"doctype": "Shop Lead", **lead})
        doc.insert()
        print(f"Shop Lead: {doc.name} from {lead['lead_name']}")

    frappe.db.commit()
    print("\nDone! 5 Tenants, 6 Shops, 20 Rent Payments, 3 Shop Leads created.")
