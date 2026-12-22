# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestNCFRange(FrappeTestCase):
	def tearDown(self):
		frappe.db.delete("NCF Range", {"company": frappe.db.get_value("Company", {}, "name")})

	def test_atomic_allocation(self):
		company = frappe.db.get_value("Company", {}, "name")
		doc = frappe.get_doc(
			{
				"doctype": "NCF Range",
				"company": company,
				"fiscal_document_code": "TEST",
				"prefix": "E31",
				"document_kind": "e-NCF",
				"start_number": 1,
				"end_number": 3,
				"current_number": 1,
				"alert_threshold": 1,
			}
		).insert()

		first = doc.allocate()
		second = doc.allocate()
		third = doc.allocate()

		self.assertEqual(first, "E310000000001")
		self.assertEqual(second, "E310000000002")
		self.assertEqual(third, "E310000000003")
		with self.assertRaises(frappe.ValidationError):
			doc.allocate()
