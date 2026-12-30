from unittest import TestCase
from decimal import Decimal

from erpnext_do.accounting import (
	build_dominican_accounting_fixture,
	build_dominican_tax_account_fixture,
	build_dominican_rounding_fixture,
	build_dgii_606_rows,
	build_dgii_607_rows,
	build_dgii_608_rows,
	build_dgii_623_rows,
	fiscal_adjustment_kind,
	round_dominican_amount,
	tax_indicator_for_rate,
	validate_dominican_withholding_amounts,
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

	def test_withholding_data_safety_bounds(self):
		values = validate_dominican_withholding_amounts(
			itbis_withheld="18.00",
			isr_withheld="20.00",
			tax_amount="18.00",
			taxable_amount="100.00",
		)
		self.assertEqual(values["itbis_withheld"], Decimal("18.00"))
		self.assertEqual(values["isr_withheld"], Decimal("20.00"))
		with self.assertRaises(ValueError):
			validate_dominican_withholding_amounts(itbis_withheld="-1")
		with self.assertRaises(ValueError):
			validate_dominican_withholding_amounts(itbis_withheld="19", tax_amount="18")

	def test_reference_debit_and_credit_adjustments(self):
		self.assertEqual(fiscal_adjustment_kind("33"), "Debit Note")
		self.assertEqual(fiscal_adjustment_kind("34"), "Credit Note")
		self.assertEqual(fiscal_adjustment_kind("31", is_return=True), "Credit Note")

	def test_accounting_fixture_sign_and_amounts(self):
		credit = build_dominican_accounting_fixture(
			gross_amount="118.00",
			tax_amount="18.00",
			itbis_withheld="18.00",
			isr_withheld="20.00",
			document_code="34",
		)
		self.assertEqual(credit["document_kind"], "Credit Note")
		self.assertEqual(credit["sign"], -1)
		self.assertEqual(credit["taxable_amount"], Decimal("100.00"))
		self.assertEqual(credit["tax_amount"], Decimal("18.00"))

		debit = build_dominican_accounting_fixture(
			gross_amount="118.00",
			tax_amount="18.00",
			document_code="33",
		)
		self.assertEqual(debit["document_kind"], "Debit Note")
		self.assertEqual(debit["sign"], 1)

	def test_reference_tax_account_and_rounding_fixtures(self):
		account = build_dominican_tax_account_fixture("Dominican ITBIS Test", "Sales ITBIS")
		self.assertEqual(account["dgii_account_type"], "Sales ITBIS")
		rounding = build_dominican_rounding_fixture("118.004", "118.00")
		self.assertEqual(rounding["rounding_difference"], Decimal("-0.00"))
		with self.assertRaises(ValueError):
			build_dominican_tax_account_fixture("", "Rounding")
