import frappe

from erpnext_do.accounting import build_dgii_607_rows
from erpnext_do.report.dgii_reference_utils import attach_fiscal_document


COLUMNS = [
	{"fieldname":"period","label":"Period","fieldtype":"Data","width":90},
	{"fieldname":"rnc_or_cedula","label":"RNC/Cédula","fieldtype":"Data","width":110},
	{"fieldname":"fiscal_number","label":"NCF/e-NCF","fieldtype":"Data","width":130},
	{"fieldname":"customer","label":"Customer","fieldtype":"Link","options":"Customer","width":180},
	{"fieldname":"itbis_indicator","label":"ITBIS Indicator","fieldtype":"Data","width":110},
	{"fieldname":"taxable_amount","label":"Taxable Amount","fieldtype":"Currency","width":120},
	{"fieldname":"itbis","label":"ITBIS","fieldtype":"Currency","width":100},
	{"fieldname":"grand_total","label":"Grand Total","fieldtype":"Currency","width":120},
	{"fieldname":"dgii_state","label":"DGII State","fieldtype":"Data","width":110},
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
			"docstatus": 1,
		},
		fields=[
			"name", "posting_date", "customer", "do_fiscal_number",
			"do_itbis_indicator", "do_dgii_state", "base_net_total",
			"base_total_taxes_and_charges", "base_grand_total",
		],
		order_by="posting_date asc, name asc",
	)
	for invoice in invoices:
		customer = frappe.db.get_value("Customer", invoice.customer, ["tax_id", "do_rnc"], as_dict=True)
		invoice.do_rnc = customer.do_rnc if customer and customer.do_rnc else (customer.tax_id if customer else None)

	invoices = attach_fiscal_document(invoices, "Sales Invoice")

	return COLUMNS, build_dgii_607_rows(invoices)
