frappe.ready(function() {
    var params = new URLSearchParams(window.location.search);
    var shop = params.get("shop");
    if (shop) {
        frappe.web_form.set_value("shop", shop);
    }
});
