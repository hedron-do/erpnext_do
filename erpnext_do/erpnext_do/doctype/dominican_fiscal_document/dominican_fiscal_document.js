frappe.ui.form.on("Dominican Fiscal Document", {
	refresh(frm) {
		if (frm.doc.dgii_state === "Accepted") {
			frm.dashboard.add_comment(__("DGII state is accepted. Confirm ERP accounting state separately."), "green", true);
		} else if (frm.doc.dgii_state === "Rejected") {
			frm.dashboard.add_comment(__("DGII state is rejected. ERP accounting remains independent."), "orange", true);
		}
	},
});
