import frappe


def attach_fiscal_document(invoices, source_doctype):
	"""Attach the first persistent Dominican fiscal record to each source invoice."""
	for invoice in invoices:
		fiscal = frappe.db.get_value(
			"Dominican Fiscal Document",
			{
				"source_doctype": source_doctype,
				"source_docname": invoice.name,
			},
			[
				"document_code",
				"fiscal_number",
				"accounting_state",
				"fiscal_state",
				"dgii_state",
				"original_fiscal_document",
			],
			as_dict=True,
		)
		invoice.do_fiscal_document_code = fiscal.document_code if fiscal else getattr(invoice, "do_fiscal_document_code", None)
		invoice.do_fiscal_number = fiscal.fiscal_number if fiscal else getattr(invoice, "do_fiscal_number", None)
		invoice.do_dgii_state = fiscal.dgii_state if fiscal else getattr(invoice, "do_dgii_state", None) or "Not Submitted"
		invoice.do_accounting_state = fiscal.accounting_state if fiscal else None
		invoice.do_fiscal_state = fiscal.fiscal_state if fiscal else None
		invoice.do_original_fiscal_document = fiscal.original_fiscal_document if fiscal else None
	return invoices
