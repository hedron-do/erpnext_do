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
