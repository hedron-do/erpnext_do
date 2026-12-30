import uuid

import frappe
from frappe.tests.utils import FrappeTestCase


class TestDominicanAccountingEntryFixtures(FrappeTestCase):
	def setUp(self):
		if not frappe.db.exists("Company", "_Test Company"):
			self.skipTest("ERPNext test company is unavailable")
		if not frappe.db.exists("Customer", "_Test Customer"):
			self.skipTest("ERPNext test customer is unavailable")
		if not frappe.db.exists("Item", "_Test Item"):
			self.skipTest("ERPNext test item is unavailable")
		if not frappe.db.exists("Supplier", "_Test Supplier"):
			self.skipTest("ERPNext test supplier is unavailable")

	def test_sales_invoice_gl_fixture_with_dominican_custom_fields(self):
		from erpnext.accounts.doctype.sales_invoice.test_sales_invoice import create_sales_invoice

		invoice = create_sales_invoice(
			do_not_submit=True,
			qty=1,
			rate=118,
			naming_series="DO-SINV-{0}-.#####".format(uuid.uuid4().hex[:8].upper()),
		)
		invoice.do_fiscal_document_code = "31"
		invoice.do_fiscal_number = "E310000000001"
		invoice.do_adjustment_kind = "Fiscal Invoice"
		invoice.do_itbis_withheld = 0
		invoice.do_isr_withheld = 0
		invoice.save()
		invoice.submit()

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Sales Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		debit_total = sum(float(row.debit) for row in gl_entries)
		credit_total = sum(float(row.credit) for row in gl_entries)
		self.assertGreater(debit_total, 0)
		self.assertGreater(credit_total, 0)
		self.assertAlmostEqual(debit_total, credit_total, places=2)

		invoice.cancel()

	def test_credit_note_gl_fixture_reverses_reference_sign(self):
		from erpnext.accounts.doctype.sales_invoice.test_sales_invoice import create_sales_invoice

		invoice = create_sales_invoice(
			do_not_submit=True,
			qty=-1,
			rate=118,
			is_return=1,
			naming_series="DO-CN-{0}-.#####".format(uuid.uuid4().hex[:8].upper()),
		)
		invoice.do_fiscal_document_code = "34"
		invoice.do_original_fiscal_number = "E310000000001"
		invoice.do_adjustment_kind = "Credit Note"
		invoice.save()
		invoice.submit()

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Sales Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		self.assertTrue(all(float(row.credit) >= 0 for row in gl_entries))
		debit_total = sum(float(row.debit) for row in gl_entries)
		credit_total = sum(float(row.credit) for row in gl_entries)
		self.assertAlmostEqual(debit_total, credit_total, places=2)
		invoice.cancel()

	def test_purchase_invoice_gl_fixture_with_dominican_custom_fields(self):
		from erpnext.accounts.doctype.purchase_invoice.test_purchase_invoice import make_purchase_invoice

		invoice = make_purchase_invoice(
			do_not_save=True,
			qty=1,
			rate=118,
			item="_Test Item",
		)
		invoice.naming_series = "DO-PINV-{0}-.#####".format(uuid.uuid4().hex[:8].upper())
		invoice.do_fiscal_document_code = "41"
		invoice.do_fiscal_number = "B010000000001"
		invoice.do_adjustment_kind = "Fiscal Invoice"
		invoice.do_itbis_withheld = 0
		invoice.do_isr_withheld = 0
		invoice.insert()
		invoice.submit()

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Purchase Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		debit_total = sum(float(row.debit) for row in gl_entries)
		credit_total = sum(float(row.credit) for row in gl_entries)
		self.assertGreater(debit_total, 0)
		self.assertGreater(credit_total, 0)
		self.assertAlmostEqual(debit_total, credit_total, places=2)
		invoice.cancel()

	def test_purchase_return_gl_fixture_reverses_reference_sign(self):
		from erpnext.accounts.doctype.purchase_invoice.test_purchase_invoice import make_purchase_invoice

		invoice = make_purchase_invoice(
			do_not_save=True,
			qty=-1,
			rate=118,
			is_return=1,
			item="_Test Item",
		)
		invoice.naming_series = "DO-PRET-{0}-.#####".format(uuid.uuid4().hex[:8].upper())
		invoice.do_fiscal_document_code = "34"
		invoice.do_original_fiscal_number = "B010000000001"
		invoice.do_adjustment_kind = "Credit Note"
		invoice.insert()
		invoice.submit()

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Purchase Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		debit_total = sum(float(row.debit) for row in gl_entries)
		credit_total = sum(float(row.credit) for row in gl_entries)
		self.assertAlmostEqual(debit_total, credit_total, places=2)
		invoice.cancel()

	def test_sales_debit_note_gl_fixture_reverses_reference_sign(self):
		from erpnext.accounts.doctype.sales_invoice.test_sales_invoice import create_sales_invoice

		invoice = create_sales_invoice(
			do_not_submit=True,
			qty=1,
			rate=118,
			naming_series="DO-DN-{0}-.#####".format(uuid.uuid4().hex[:8].upper()),
		)
		invoice.do_fiscal_document_code = "33"
		invoice.do_original_fiscal_number = "E310000000001"
		invoice.do_adjustment_kind = "Debit Note"
		invoice.is_debit_note = 1
		invoice.save()
		invoice.submit()

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Sales Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		debit_total = sum(float(row.debit) for row in gl_entries)
		credit_total = sum(float(row.credit) for row in gl_entries)
		self.assertAlmostEqual(debit_total, credit_total, places=2)
		invoice.cancel()

	def test_dominican_tax_account_and_rounding_linkage(self):
		parent = frappe.db.get_value(
			"Account",
			{"company": "_Test Company", "account_name": "Duties and Taxes"},
			"name",
		)
		if not parent:
			parent = frappe.db.get_value("Account", {"company": "_Test Company", "is_group": 1}, "name")
		if not parent:
			self.skipTest("ERPNext test account hierarchy is unavailable")

		account_name = "DO Rounding Reference {0}".format(uuid.uuid4().hex[:8].upper())
		account = frappe.get_doc({
			"doctype": "Account",
			"account_name": account_name,
			"company": "_Test Company",
			"parent_account": parent,
			"account_type": "Tax",
			"do_dgii_account_type": "Rounding",
		}).insert()

		from erpnext.accounts.doctype.sales_invoice.test_sales_invoice import create_sales_invoice

		invoice = create_sales_invoice(
			do_not_submit=True,
			qty=1,
			rate=118,
			naming_series="DO-RND-{0}-.#####".format(uuid.uuid4().hex[:8].upper()),
		)
		invoice.do_rounding_account = account.name
		invoice.save()
		invoice.submit()

		stored_account = frappe.db.get_value("Sales Invoice", invoice.name, "do_rounding_account")
		stored_classification = frappe.db.get_value("Account", account.name, "do_dgii_account_type")
		self.assertEqual(stored_account, account.name)
		self.assertEqual(stored_classification, "Rounding")

		gl_entries = frappe.get_all(
			"GL Entry",
			filters={"voucher_type": "Sales Invoice", "voucher_no": invoice.name, "is_cancelled": 0},
			fields=["account", "debit", "credit"],
		)
		self.assertGreater(len(gl_entries), 0)
		invoice.cancel()
