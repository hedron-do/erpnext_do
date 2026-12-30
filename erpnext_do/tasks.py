import hashlib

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


def build_ecf_idempotency_key(company, source_doctype, source_docname, environment, fiscal_document_code, fiscal_number):
	payload = "|".join(str(value or "") for value in (
		company,
		source_doctype,
		source_docname,
		environment,
		fiscal_document_code,
		fiscal_number,
	))
	return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _create_ecf_queue_after_commit(company, source_doctype, source_docname, environment, fiscal_document_code, fiscal_number):
	settings = frappe.db.get_value(
		"Dominican Republic Settings",
		{"company": company},
		["enable_localization", "enable_production", "environment"],
		as_dict=True,
	)
	if not settings or not settings.enable_localization:
		return None

	environment = settings.environment or environment or "Test"
	fiscal = frappe.db.exists(
		"Dominican Fiscal Document",
		{
			"company": company,
			"source_doctype": source_doctype,
			"source_docname": source_docname,
			"document_code": fiscal_document_code,
			"fiscal_number": fiscal_number,
		},
	)
	if fiscal:
		fiscal_name = fiscal
	else:
		fiscal = frappe.get_doc({
			"doctype": "Dominican Fiscal Document",
			"company": company,
			"source_doctype": source_doctype,
			"source_docname": source_docname,
			"document_code": fiscal_document_code,
			"fiscal_number": fiscal_number,
			"accounting_state": "Submitted",
			"fiscal_state": "Draft",
			"dgii_state": "Not Submitted",
		}).insert()
		fiscal_name = fiscal.name

	idempotency_key = build_ecf_idempotency_key(
		company,
		source_doctype,
		source_docname,
		environment,
		fiscal_document_code,
		fiscal_number,
	)
	if frappe.db.exists("Dominican ECF Submission", {"idempotency_key": idempotency_key}):
		return frappe.db.get_value("Dominican ECF Submission", {"idempotency_key": idempotency_key}, "name")

	queue = frappe.get_doc({
		"doctype": "Dominican ECF Submission",
		"company": company,
		"fiscal_document": fiscal_name,
		"source_doctype": source_doctype,
		"source_docname": source_docname,
		"idempotency_key": idempotency_key,
		"environment": environment,
		"state": "Draft",
	}).insert()
	queue.queue_submission()
	return queue.name


def enqueue_ecf_after_submit(doc, method=None):
	"""Schedule durable Dominican e-CF queue creation after the invoice commit."""
	if getattr(doc, "docstatus", 0) != 1:
		return
	fiscal_document_code = getattr(doc, "do_fiscal_document_code", None)
	fiscal_number = getattr(doc, "do_fiscal_number", None)
	if not fiscal_document_code or not fiscal_number:
		return

	company = doc.company
	frappe.db.after_commit.add(lambda: _create_ecf_queue_after_commit(
		company,
		doc.doctype,
		doc.name,
		None,
		fiscal_document_code,
		fiscal_number,
	))
