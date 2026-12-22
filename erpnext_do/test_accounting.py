from unittest import TestCase
from decimal import Decimal

from erpnext_do.accounting import round_dominican_amount, tax_indicator_for_rate


class TestDominicanAccountingHelpers(TestCase):
	def test_decimal_rounding(self):
		self.assertEqual(round_dominican_amount("10.125"), Decimal("10.13"))
		self.assertEqual(round_dominican_amount("10.124"), Decimal("10.12"))

	def test_reference_tax_indicator_mapping(self):
		self.assertEqual(tax_indicator_for_rate("18"), "1")
		self.assertEqual(tax_indicator_for_rate("16"), "2")
		self.assertEqual(tax_indicator_for_rate("0"), "3")
		self.assertIsNone(tax_indicator_for_rate("8"))
