from unittest import TestCase
from decimal import Decimal

from erpnext_do.accounting import (
	build_dgii_606_rows,
	build_dgii_607_rows,
	build_dgii_608_rows,
	build_dgii_623_rows,
	round_dominican_amount,
	tax_indicator_for_rate,
)


class TestDominicanAccountingHelpers(TestCase):
	def test_decimal_rounding(self):
		self.assertEqual(round_dominican_amount("10.125"), Decimal("10.13"))
		self.assertEqual(round_dominican_amount("10.124"), Decimal("10.12"))

	def test_reference_tax_indicator_mapping(self):
		self.assertEqual(tax_indicator_for_rate("18"), "1")
		self.assertEqual(tax_indicator_for_rate("16"), "2")
		self.assertEqual(tax_indicator_for_rate("0"), "3")
		self.assertIsNone(tax_indicator_for_rate("8"))

	def test_build_dgii_606_rows(self):
		rows = build_dgii_606_rows([{
			"posting_date": "2026-12-29",
			"tax_id": "101234567",
			"do_fiscal_number": "B010000000001",
			"supplier": "Supplier A",
			"do_good_type": "02 - Work, Supplies and Services",
			"do_itbis_indicator": "1 - 18%",
			"base_net_total": "100.00",
			"base_total_taxes_and_charges": "18.00",
			"do_itbis_withheld": "9.00",
			"do_isr_withheld": "2.00",
			"base_grand_total": "118.00",
			"name": "PINV-0001",
		}])
		self.assertEqual(rows[0]["period"], "202612")
		self.assertEqual(rows[0]["rnc_or_cedula"], "101234567")
		self.assertEqual(rows[0]["itbis"], Decimal("18.00"))

	def test_build_dgii_607_rows(self):
		rows = build_dgii_607_rows([{
			"posting_date": "2026-12-29",
			"tax_id": "131234567",
			"do_fiscal_number": "E310000000001",
			"customer": "Customer A",
			"do_itbis_indicator": "1 - 18%",
			"base_net_total": "200.00",
			"base_total_taxes_and_charges": "36.00",
			"base_grand_total": "236.00",
			"name": "SINV-0001",
			"do_dgii_state": "Accepted",
		}])
		self.assertEqual(rows[0]["period"], "202612")
		self.assertEqual(rows[0]["dgii_state"], "Accepted")
		self.assertEqual(rows[0]["grand_total"], Decimal("236.00"))

	def test_build_dgii_608_rows(self):
		rows = build_dgii_608_rows([{
			"posting_date": "2026-12-29",
			"do_fiscal_number": "E310000000010",
			"do_fiscal_document_code": "31",
			"do_cancellation_reason": "Correction of information",
			"modified": "2026-12-29 12:00:00",
			"name": "SINV-CANCEL-0001",
		}])
		self.assertEqual(rows[0]["period"], "202612")
		self.assertEqual(rows[0]["document_type"], "31")
		self.assertEqual(rows[0]["reference"], "SINV-CANCEL-0001")

	def test_build_dgii_623_rows(self):
		rows = build_dgii_623_rows([{
			"posting_date": "2026-12-29",
			"tax_id": "101234567",
			"supplier": "Supplier A",
			"do_fiscal_number": "B010000000015",
			"do_itbis_indicator": "1 - 18%",
			"base_net_total": "1000.00",
			"do_itbis_withheld": "180.00",
			"do_isr_withheld": "20.00",
			"base_grand_total": "1180.00",
			"name": "PINV-623-0001",
		}])
		self.assertEqual(rows[0]["period"], "202612")
		self.assertEqual(rows[0]["itbis_withheld"], Decimal("180.00"))
		self.assertEqual(rows[0]["isr_withheld"], Decimal("20.00"))
