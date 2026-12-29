# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestDominicanECFSubmission(FrappeTestCase):
	def tearDown(self):
		frappe.db.delete("Dominican ECF Submission")
		frappe.db.delete("Dominican Fiscal Document", {"document_code": "QUEUE-TEST"})

	def test_duplicate_and_disabled_processing(self):
		company = frappe.db.get_value("Company", {}, "name")
		fiscal = frappe.get_doc({
			"doctype": "Dominican Fiscal Document",
			"company": company,
			"source_doctype": "Company",
			"source_docname": company,
			"document_code": "QUEUE-TEST",
			"fiscal_number": "QUEUE-TEST-001",
			"accounting_state": "Submitted",
			"fiscal_state": "Draft",
			"dgii_state": "Not Submitted",
		}).insert()
		first = frappe.get_doc({
			"doctype": "Dominican ECF Submission",
			"company": company,
			"fiscal_document": fiscal.name,
			"source_doctype": "Company",
			"source_docname": company,
			"idempotency_key": "QUEUE-TEST-ID-001",
			"environment": "Test",
			"state": "Draft",
			"max_attempts": 2,
		}).insert()
		first.queue_submission()

		with self.assertRaises(frappe.ValidationError):
			frappe.get_doc({
				"doctype": "Dominican ECF Submission",
				"company": company,
				"fiscal_document": fiscal.name,
				"source_doctype": "Company",
				"source_docname": company,
				"idempotency_key": "QUEUE-TEST-ID-002",
				"environment": "Test",
				"state": "Draft",
			}).insert()

		first.process_submission()
		first.reload()
		self.assertEqual(first.attempts, 1)
		self.assertEqual(first.state, "Retrying")
		self.assertIsNone(first.track_id)
