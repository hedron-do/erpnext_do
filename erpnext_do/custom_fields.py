from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def get_custom_fields():
	return {
		"Sales Invoice": [
			{"fieldname":"do_fiscal_document_code","label":"Fiscal Document Code","fieldtype":"Data","insert_after":"naming_series"},
			{"fieldname":"do_fiscal_number","label":"Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_document_code","description":"Assigned NCF/e-NCF fiscal number"},
			{"fieldname":"do_fiscal_valid_until","label":"Fiscal Valid Until","fieldtype":"Date","insert_after":"do_fiscal_number"},
			{"fieldname":"do_original_fiscal_number","label":"Original Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_valid_until"},
			{"fieldname":"do_qr_url","label":"Fiscal QR URL","fieldtype":"Small Text","insert_after":"do_original_fiscal_number","read_only":1},
			{"fieldname":"do_security_code","label":"Fiscal Security Code","fieldtype":"Data","insert_after":"do_qr_url","read_only":1},
			{"fieldname":"do_dgii_state","label":"DGII State","fieldtype":"Select","options":"\nNot Submitted\nQueued\nSubmitted\nAccepted\nRejected\nContingency\nCancelled","default":"Not Submitted","insert_after":"do_security_code","read_only":1},
		],
		"Purchase Invoice": [
			{"fieldname":"do_fiscal_document_code","label":"Fiscal Document Code","fieldtype":"Data","insert_after":"naming_series"},
			{"fieldname":"do_fiscal_number","label":"Supplier Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_document_code"},
			{"fieldname":"do_fiscal_valid_until","label":"Fiscal Valid Until","fieldtype":"Date","insert_after":"do_fiscal_number"},
			{"fieldname":"do_good_type","label":"Dominican Goods/Services Type","fieldtype":"Select","options":"\n01 - Personal Expenses\n02 - Work, Supplies and Services\n03 - Rentals\n04 - Fixed Assets\n05 - Representation Expenses\n06 - Other Admissible Deductions\n07 - Financial Expenses\n08 - Extraordinary Expenses\n09 - Cost of Sales\n10 - Acquisitions of Assets\n11 - Insurance","insert_after":"do_fiscal_valid_until"},
		],
	}


def setup_custom_fields():
	create_custom_fields(get_custom_fields(), ignore_validate=True)
