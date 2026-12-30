from decimal import Decimal, ROUND_HALF_UP


def round_dominican_amount(amount, places="0.01"):
	"""Round a decimal amount using explicit decimal half-up behavior.

	This is a general arithmetic helper; it does not assert DGII invoice rounding policy.
	"""
	value = Decimal(str(amount if amount is not None else "0"))
	quantum = Decimal(places)
	return value.quantize(quantum, rounding=ROUND_HALF_UP)


def tax_indicator_for_rate(rate):
	"""Map only common test/reference ITBIS rate labels to module indicators."""
	mapping = {
		Decimal("18"): "1",
		Decimal("16"): "2",
		Decimal("0"): "3",
	}
	try:
		return mapping[Decimal(str(rate))]
	except (KeyError, TypeError):
		return None


def build_dgii_606_rows(invoices):
	"""Build reference 606 purchase rows; not an official export layout."""
	rows = []
	for invoice in invoices:
		rows.append({
			"period": invoice.get("posting_date").strftime("%Y%m") if hasattr(invoice.get("posting_date"), "strftime") else str(invoice.get("posting_date", ""))[:7].replace("-", ""),
			"rnc_or_cedula": invoice.get("do_rnc") or invoice.get("tax_id") or "",
			"fiscal_number": invoice.get("do_fiscal_number") or "",
			"supplier": invoice.get("supplier") or "",
			"goods_type": invoice.get("do_good_type") or "",
			"itbis_indicator": invoice.get("do_itbis_indicator") or "",
			"taxable_amount": round_dominican_amount(invoice.get("base_net_total") or 0),
			"itbis": round_dominican_amount(invoice.get("base_total_taxes_and_charges") or 0),
			"itbis_withheld": round_dominican_amount(invoice.get("do_itbis_withheld") or 0),
			"isr_withheld": round_dominican_amount(invoice.get("do_isr_withheld") or 0),
			"grand_total": round_dominican_amount(invoice.get("base_grand_total") or 0),
			"reference": invoice.get("name") or "",
		})
	return rows


def build_dgii_607_rows(invoices):
	"""Build reference 607 sales rows; not an official export layout."""
	rows = []
	for invoice in invoices:
		rows.append({
			"period": invoice.get("posting_date").strftime("%Y%m") if hasattr(invoice.get("posting_date"), "strftime") else str(invoice.get("posting_date", ""))[:7].replace("-", ""),
			"rnc_or_cedula": invoice.get("do_rnc") or invoice.get("tax_id") or "",
			"fiscal_number": invoice.get("do_fiscal_number") or "",
			"customer": invoice.get("customer") or "",
			"itbis_indicator": invoice.get("do_itbis_indicator") or "",
			"taxable_amount": round_dominican_amount(invoice.get("base_net_total") or 0),
			"itbis": round_dominican_amount(invoice.get("base_total_taxes_and_charges") or 0),
			"grand_total": round_dominican_amount(invoice.get("base_grand_total") or 0),
			"reference": invoice.get("name") or "",
			"dgii_state": invoice.get("do_dgii_state") or "Not Submitted",
		})
	return rows


def build_dgii_608_rows(invoices):
	"""Build reference cancellation rows; not an official DGII 608 export."""
	rows = []
	for invoice in invoices:
		rows.append({
			"period": invoice.get("posting_date").strftime("%Y%m") if hasattr(invoice.get("posting_date"), "strftime") else str(invoice.get("posting_date", ""))[:7].replace("-", ""),
			"fiscal_number": invoice.get("do_fiscal_number") or "",
			"document_type": invoice.get("do_fiscal_document_code") or "",
			"modification_reason": invoice.get("do_cancellation_reason") or "",
			"cancelled_on": invoice.get("modified") or "",
			"reference": invoice.get("name") or "",
		})
	return rows


def build_dgii_623_rows(invoices):
	"""Build reference withholding rows; not an official DGII 623 export."""
	rows = []
	for invoice in invoices:
		rows.append({
			"period": invoice.get("posting_date").strftime("%Y%m") if hasattr(invoice.get("posting_date"), "strftime") else str(invoice.get("posting_date", ""))[:7].replace("-", ""),
			"rnc_or_cedula": invoice.get("do_rnc") or invoice.get("tax_id") or "",
			"supplier": invoice.get("supplier") or "",
			"fiscal_number": invoice.get("do_fiscal_number") or "",
			"itbis_indicator": invoice.get("do_itbis_indicator") or "",
			"taxable_amount": round_dominican_amount(invoice.get("base_net_total") or 0),
			"itbis_withheld": round_dominican_amount(invoice.get("do_itbis_withheld") or 0),
			"isr_withheld": round_dominican_amount(invoice.get("do_isr_withheld") or 0),
			"grand_total": round_dominican_amount(invoice.get("base_grand_total") or 0),
			"reference": invoice.get("name") or "",
		})
	return rows


def validate_dominican_withholding_amounts(itbis_withheld=0, isr_withheld=0, tax_amount=0, taxable_amount=0):
	"""Validate only non-negative and basic upper-bound withholding inputs.

	This is a data-safety helper, not a calculation or assertion of Dominican statutory withholding rules.
	"""
	itbis = round_dominican_amount(itbis_withheld)
	isr = round_dominican_amount(isr_withheld)
	tax = round_dominican_amount(tax_amount)
	taxable = round_dominican_amount(taxable_amount)

	if itbis < 0 or isr < 0:
		raise ValueError("Withholding amounts cannot be negative")
	if itbis > tax:
		raise ValueError("ITBIS withheld cannot exceed the reference tax amount")
	if isr > taxable:
		raise ValueError("ISR withheld cannot exceed the reference taxable amount")
	return {"itbis_withheld": itbis, "isr_withheld": isr}


def fiscal_adjustment_kind(document_code, is_return=False):
	"""Map historical/reference document codes 33/34 to debit/credit notes only.

	The mapping requires confirmation against the current official DGII document list.
	"""
	code = str(document_code or "").strip()
	if code == "33":
		return "Debit Note"
	if code == "34":
		return "Credit Note"
	if is_return:
		return "Credit Note"
	return "Fiscal Invoice"


def build_dominican_accounting_fixture(
	gross_amount,
	tax_amount=0,
	itbis_withheld=0,
	isr_withheld=0,
	document_code=None,
	is_return=False,
):
	"""Build a reference amount/sign fixture; it does not post or calculate accounting entries."""
	gross = round_dominican_amount(gross_amount)
	tax = round_dominican_amount(tax_amount)
	withholding = validate_dominican_withholding_amounts(
		itbis_withheld=itbis_withheld,
		isr_withheld=isr_withheld,
		tax_amount=tax,
		taxable_amount=gross,
	)
	if gross < 0 or tax < 0:
		raise ValueError("Gross and tax amounts cannot be negative")

	kind = fiscal_adjustment_kind(document_code, is_return=is_return)
	sign = -1 if kind in ("Credit Note",) or is_return else 1
	return {
		"document_kind": kind,
		"sign": sign,
		"taxable_amount": round_dominican_amount(gross - tax),
		"tax_amount": tax,
		"itbis_withheld": withholding["itbis_withheld"],
		"isr_withheld": withholding["isr_withheld"],
	}


DOMINICAN_DGII_ACCOUNT_TYPES = frozenset({
	"Sales ITBIS",
	"Purchase ITBIS",
	"ITBIS Withholding",
	"ISR Withholding",
	"Rounding",
	"Other",
})


def validate_dominican_dgii_account_type(account_type):
	"""Validate an ERP-native Dominican account classification label.

	This checks only the app's bounded reference enum, not statutory account placement.
	"""
	value = str(account_type or "").strip()
	if value and value not in DOMINICAN_DGII_ACCOUNT_TYPES:
		raise ValueError("Unsupported Dominican DGII account classification")
	return value


def build_dominican_rounding_fixture(reference_amount, rounded_amount):
	"""Build an ERP-native rounding-difference fixture; no DGII policy is asserted."""
	reference = round_dominican_amount(reference_amount)
	rounded = round_dominican_amount(rounded_amount)
	return {
		"reference_amount": reference,
		"rounded_amount": rounded,
		"rounding_difference": round_dominican_amount(rounded - reference),
	}


def build_dominican_tax_account_fixture(account_name, account_type):
	"""Build a reference tax-account setup fixture without posting or statutory sign-off."""
	classification = validate_dominican_dgii_account_type(account_type)
	if not str(account_name or "").strip():
		raise ValueError("Account name is required")
	return {"account_name": str(account_name).strip(), "dgii_account_type": classification}
