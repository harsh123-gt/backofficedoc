def route_document(label):
    routes = {
        "invoice": "Accounts Department",
        "purchase order": "Procurement Department",
        "contract": "Legal Department"
    }
    return routes.get(label.lower(), "Unknown Department")
