frappe.ui.form.on("Dominican Republic Settings", {
	refresh(frm) {
		if (frm.doc.environment === "Production" && !frm.doc.enable_production) {
			frm.dashboard.add_comment(
				frappe._("Production use is disabled until explicit approval and certificate review."),
				"red",
				true,
			);
		}
	},
});
