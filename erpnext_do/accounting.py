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
