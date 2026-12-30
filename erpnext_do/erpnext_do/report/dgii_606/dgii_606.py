import frappe

from erpnext_do.accounting import build_dgii_606_rows
from erpnext_do.report.dgii_reference_utils import attach_fiscal_document


COLUMNS = [
	{"fieldname":"period","label":"Period","fieldtype":"Data","width":90},
	{"fieldname":"rnc_or_cedula","label":"RNC/Cédula","fieldtype":"Data","width":110},
	{"fieldname":"fiscal_number","label":"NCF/e-NCF","fieldtype":"Data","width":130},
	{"fieldname":"supplier","label":"Supplier","fieldtype":"Link","options":"Supplier","width":180},
	{"fieldname":"goods_type","label":"Goods/Service Type","fieldtype":"Data","width":160},
	{"fieldname":"itbis_indicator","label":"ITBIS Indicator","fieldtype":"Data","width":110},
	{"fieldname":"taxable_amount","label":"Taxable Amount","fieldtype":"Currency","width":120},
	{"fieldname":"itbis","label":"ITBIS","fieldtype":"Currency","width":100},
	{"fieldname":"itbis_withheld","label":"ITBIS Withheld","fieldtype":"Currency","width":120},
	{"fieldname":"isr_withheld","label":"ISR Withheld","fieldtype":"Currency","width":110},
	{"fieldname":"grand_total","label":"Grand Total","fieldtype":"Currency","width":120},
	{"fieldname":"reference","label":"Invoice","fieldtype":"Link","options":"Purchase Invoice","width":130},
]


def execute(filters=None):
	filters = frappe._dict(filters or {})
	if not filters.company:
		frappe.throw("Company is required")
	if not filters.from_date or not filters.to_date:
		frappe.throw("From Date and To Date are required")

	invoices = frappe.get_all(
		"Purchase Invoice",
		filters={
			"company": filters.company,
			"posting_date": ["between", [filters.from_date, filters.to_date]],
			"docstatus": 1,
		},
		fields=[
			"name", "posting_date", "supplier", "do_fiscal_number",
			"do_good_type", "do_itbis_indicator", "do_itbis_withheld", "do_isr_withheld",
			"base_net_total", "base_total_taxes_and_charges", "base_grand_total",
		],
		order_by="posting_date asc, name asc",
	)
	for invoice in invoices:
		supplier = frappe.db.get_value("Supplier", invoice.supplier, ["tax_id", "do_rnc"], as_dict=True)
		invoice.do_rnc = supplier.do_rnc if supplier and supplier.do_rnc else (supplier.tax_id if supplier else None)

	invoices = attach_fiscal_document(invoices, "Purchase Invoice")

	return COLUMNS, build_dgii_606_rows(invoices)
