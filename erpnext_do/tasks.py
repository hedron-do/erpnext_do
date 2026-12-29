import frappe


def process_ecf_queue():
	"""Process enabled, due Dominican e-CF submission jobs without network transport."""
	names = frappe.get_all(
		"Dominican ECF Submission",
		filters={
			"state": ["in", ["Queued", "Retrying"]],
			"attempts": ["<", 5],
		},
		pluck="name",
		limit=20,
	)
	for name in names:
		doc = frappe.get_doc("Dominican ECF Submission", name)
		if doc.next_retry and doc.next_retry > frappe.utils.now_datetime():
			continue
		doc.process_submission()
