frappe.ui.form.on("Dominican ECF Submission", {
	refresh(frm) {
		if (!frm.is_new() && ["Draft", "Queued", "Retrying"].includes(frm.doc.state)) {
			frm.add_custom_button(__("Queue Submission"), () => frm.call("queue_submission").then(() => frm.reload_doc()));
			frm.add_custom_button(__("Process Now"), () => frm.call("process_submission").then(() => frm.reload_doc()), __("Actions"));
		}
	},
});
