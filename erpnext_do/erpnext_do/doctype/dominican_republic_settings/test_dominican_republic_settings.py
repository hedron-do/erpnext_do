# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestDominicanRepublicSettings(FrappeTestCase):
	def tearDown(self):
		frappe.db.delete("Dominican Republic Settings")

	def test_production_requires_explicit_enablement(self):
		company = frappe.db.get_value("Company", {}, "name")
		settings = frappe.get_doc(
			{
				"doctype": "Dominican Republic Settings",
				"company": company,
				"enable_localization": 1,
				"environment": "Production",
				"enable_production": 0,
			}
		)

		with self.assertRaises(frappe.ValidationError):
			settings.insert()
