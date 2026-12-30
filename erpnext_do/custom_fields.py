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
			{"fieldname":"do_itbis_indicator","label":"ITBIS Indicator","fieldtype":"Select","options":"\n1 - 18%\n2 - 16%\n3 - 0%\n4 - Exempt","insert_after":"naming_series"},
			{"fieldname":"do_tax_included","label":"Tax Included in Item Amount","fieldtype":"Check","default":"0","insert_after":"do_itbis_indicator"},
			{"fieldname":"do_itbis_withheld","label":"ITBIS Withheld","fieldtype":"Currency","insert_after":"do_tax_included"},
			{"fieldname":"do_isr_withheld","label":"ISR Withheld","fieldtype":"Currency","insert_after":"do_itbis_withheld"},
			{"fieldname":"do_rounding_account","label":"Dominican Rounding Account","fieldtype":"Link","options":"Account","insert_after":"do_isr_withheld"},
			{"fieldname":"do_cancellation_reason","label":"DGII Cancellation Reason","fieldtype":"Small Text","insert_after":"do_original_fiscal_number"},
			{"fieldname":"do_adjustment_kind","label":"Dominican Adjustment Kind","fieldtype":"Select","options":"\nFiscal Invoice\nDebit Note\nCredit Note","default":"Fiscal Invoice","insert_after":"do_original_fiscal_number","description":"Reference classification only; confirm against the current official DGII document code."},
		],
		"Purchase Invoice": [
			{"fieldname":"do_fiscal_document_code","label":"Fiscal Document Code","fieldtype":"Data","insert_after":"naming_series"},
			{"fieldname":"do_fiscal_number","label":"Supplier Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_document_code"},
			{"fieldname":"do_fiscal_valid_until","label":"Fiscal Valid Until","fieldtype":"Date","insert_after":"do_fiscal_number"},
			{"fieldname":"do_good_type","label":"Dominican Goods/Services Type","fieldtype":"Select","options":"\n01 - Personal Expenses\n02 - Work, Supplies and Services\n03 - Rentals\n04 - Fixed Assets\n05 - Representation Expenses\n06 - Other Admissible Deductions\n07 - Financial Expenses\n08 - Extraordinary Expenses\n09 - Cost of Sales\n10 - Acquisitions of Assets\n11 - Insurance","insert_after":"do_fiscal_valid_until"},
			{"fieldname":"do_itbis_indicator","label":"ITBIS Indicator","fieldtype":"Select","options":"\n1 - 18%\n2 - 16%\n3 - 0%\n4 - Exempt","insert_after":"naming_series"},
			{"fieldname":"do_tax_included","label":"Tax Included in Item Amount","fieldtype":"Check","default":"0","insert_after":"do_itbis_indicator"},
			{"fieldname":"do_itbis_withheld","label":"ITBIS Withheld","fieldtype":"Currency","insert_after":"do_tax_included"},
			{"fieldname":"do_isr_withheld","label":"ISR Withheld","fieldtype":"Currency","insert_after":"do_itbis_withheld"},
			{"fieldname":"do_original_fiscal_number","label":"Original Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_valid_until"},
			{"fieldname":"do_adjustment_kind","label":"Dominican Adjustment Kind","fieldtype":"Select","options":"\nFiscal Invoice\nDebit Note\nCredit Note","default":"Fiscal Invoice","insert_after":"do_original_fiscal_number","description":"Reference classification only; confirm against the current official DGII document code."},
		],
		"Company": [
			{"fieldname":"do_rnc","label":"RNC","fieldtype":"Data","insert_after":"tax_id","description":"Dominican RNC/Cédula formatting only"},
			{"fieldname":"do_company_type","label":"Dominican Company Fiscal Type","fieldtype":"Select","options":"\nJuridical Person\nNatural Person\nSpecial Taxpayer","insert_after":"do_rnc"},
		],
		"Customer": [
			{"fieldname":"do_rnc","label":"RNC/Cédula","fieldtype":"Data","insert_after":"tax_id"},
			{"fieldname":"do_taxpayer_type","label":"Dominican Taxpayer Type","fieldtype":"Select","options":"\nCredited Fiscal\nConsumer\nGovernmental\nSpecial Regime\nForeign","insert_after":"do_rnc"},
		],
		"Supplier": [
			{"fieldname":"do_rnc","label":"RNC/Cédula","fieldtype":"Data","insert_after":"tax_id"},
			{"fieldname":"do_taxpayer_type","label":"Dominican Taxpayer Type","fieldtype":"Select","options":"\nCredited Fiscal\nMinor Expense\nGovernmental\nSpecial Regime\nForeign","insert_after":"do_rnc"},
		],
		"Item": [
			{"fieldname":"do_goods_or_service","label":"Dominican Goods or Service","fieldtype":"Select","options":"\nGoods\nService","insert_after":"item_group"},
		],
		"Payment Entry": [
			{"fieldname":"do_payment_method","label":"Dominican Payment Method","fieldtype":"Select","options":"\n01 - Cash\n02 - Check/Transfer/Deposit\n03 - Card/Debit/Credit\n04 - Gift Card/Bonus\n05 - Swap\n06 - Credit\n07 - Mixed\n08 - Digital Payment","insert_after":"payment_type"},
		],
		"Account": [
			{"fieldname":"do_dgii_account_type","label":"DGII Account Classification","fieldtype":"Select","options":"\nSales ITBIS\nPurchase ITBIS\nITBIS Withholding\nISR Withholding\nRounding\nOther","insert_after":"account_type"},
		],
		"Item Tax Template": [
			{"fieldname":"do_itbis_indicator","label":"ITBIS Indicator","fieldtype":"Select","options":"\n1 - 18%\n2 - 16%\n3 - 0%\n4 - Exempt","insert_after":"title"},
		],
	}


def setup_custom_fields():
	create_custom_fields(get_custom_fields(), ignore_validate=True)
