import frappe

from erpnext_do.accounting import build_dgii_608_rows
from erpnext_do.report.dgii_reference_utils import attach_fiscal_document


COLUMNS = [
	{"fieldname":"period","label":"Period","fieldtype":"Data","width":90},
	{"fieldname":"fiscal_number","label":"Fiscal Number","fieldtype":"Data","width":130},
	{"fieldname":"document_type","label":"Document Type","fieldtype":"Data","width":110},
	{"fieldname":"modification_reason","label":"Cancellation Reason","fieldtype":"Small Text","width":180},
	{"fieldname":"cancelled_on","label":"Cancelled On","fieldtype":"Datetime","width":150},
	{"fieldname":"reference","label":"Invoice","fieldtype":"Link","options":"Sales Invoice","width":130},
]


def execute(filters=None):
	filters = frappe._dict(filters or {})
	if not filters.company:
		frappe.throw("Company is required")
	if not filters.from_date or not filters.to_date:
		frappe.throw("From Date and To Date are required")

	invoices = frappe.get_all(
		"Sales Invoice",
		filters={
			"company": filters.company,
			"posting_date": ["between", [filters.from_date, filters.to_date]],
			"docstatus": 2,
		},
		fields=[
			"name", "posting_date", "modified", "do_fiscal_number",
			"do_fiscal_document_code", "do_cancellation_reason",
		],
		order_by="posting_date asc, name asc",
	)
	invoices = attach_fiscal_document(invoices, "Sales Invoice")
	return COLUMNS, build_dgii_608_rows(invoices)
