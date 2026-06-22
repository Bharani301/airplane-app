frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {

        frm.add_custom_button(
            "Assign Seat",
            function () {

                let d = new frappe.ui.Dialog({
                    title: "Select Seat",

                    fields: [
                        {
                            label: "Seat Number",
                            fieldname: "seat",
                            fieldtype: "Data",
                            reqd: 1
                        }
                    ],

                    primary_action_label: "Assign",

                    primary_action(values) {

                        frm.set_value("seat", values.seat);

                        frm.save();

                        d.hide();
                    }
                });

                d.show();
            },
            "Actions"   // <-- இது Actions group
        );

    }
});