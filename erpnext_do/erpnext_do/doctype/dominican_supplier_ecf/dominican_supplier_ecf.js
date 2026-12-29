frappe.ui.form.on("Dominican Supplier ECF", {
	refresh(frm) {
		if (!frm.is_new()) {
			frm.add_custom_button(__("Validate Reference XSD"), () => frm.call("validate_reference_xsd").then(() => frm.reload_doc()));
			if (frm.doc.validation_status === "Valid") {
				frm.add_custom_button(__("Create Reviewed Draft"), () => frm.call("create_draft_purchase_invoice").then((r) => {
					if (r.message) frappe.set_route("Form", "Purchase Invoice", r.message);
				}));
				frm.add_custom_button(__("Accept Commercially"), () => frm.call("accept_commercially").then(() => frm.reload_doc()), __("Commercial Response"));
				frm.add_custom_button(__("Reject Commercially"), () => {
					frappe.prompt({fieldname: "reason", fieldtype: "Small Text", label: __("Rejection Reason"), reqd: 1}, (values) => frm.call("reject_commercially", values).then(() => frm.reload_doc()), __("Commercial Rejection"));
				}, __("Commercial Response"));
			}
		}
	},
});
