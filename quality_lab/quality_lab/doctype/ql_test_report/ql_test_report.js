frappe.ui.form.on("QL Test Report", {
    async test_template(frm) {
        frm.clear_table("readings");
        if (frm.doc.test_template) {
            const t = await frappe.db.get_doc("QL Test Template", frm.doc.test_template);
            (t.parameters || []).forEach(p => {
                frm.add_child("readings", {
                    parameter: p.parameter,
                    unit: p.unit,
                    min_value: p.min_value,
                    max_value: p.max_value,
                    result: "Pending"
                });
            });
        }
        frm.refresh_field("readings");
    }
});
