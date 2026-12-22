frappe.ui.form.on("NCF Range", {
	refresh(frm) {
		if (!frm.is_new() && !frm.doc.disabled) {
			frm.add_custom_button(__("Allocate Next"), () => {
				frm.call("allocate").then((r) => {
					frappe.show_alert({message: r.message, indicator: "green"});
					frm.reload_doc();
				});
			});
		}
	},
});
