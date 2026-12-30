# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.tests.utils import FrappeTestCase

from erpnext_do.erpnext_do.doctype.dominican_ecf_submission.dominican_ecf_submission import is_valid_ecf_transition


class TestDominicanECFSubmission(FrappeTestCase):
	def tearDown(self):
		frappe.db.delete("Dominican ECF Submission")
		frappe.db.delete("Dominican Fiscal Document", {"document_code": "31"})

	def test_duplicate_and_disabled_processing(self):
		company = frappe.db.get_value("Company", {}, "name")
		fiscal = frappe.get_doc({
			"doctype": "Dominican Fiscal Document",
			"company": company,
			"source_doctype": "Company",
			"source_docname": company,
			"document_code": "31",
			"fiscal_number": "E310000000001",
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

	def test_valid_ecf_transition(self):
		self.assertTrue(is_valid_ecf_transition("Draft", "Queued"))
		self.assertTrue(is_valid_ecf_transition("Queued", "Sending"))
		self.assertTrue(is_valid_ecf_transition("Sending", "Retrying"))
		self.assertTrue(is_valid_ecf_transition("Retrying", "Failed"))

	def test_invalid_ecf_transition(self):
		self.assertFalse(is_valid_ecf_transition("Draft", "Sending"))
		self.assertFalse(is_valid_ecf_transition("Queued", "Draft"))
		self.assertFalse(is_valid_ecf_transition("Sending", "Queued"))
		self.assertFalse(is_valid_ecf_transition("Failed", "Accepted"))

	def test_state_transition_matrix(self):
		self.assertTrue(is_valid_ecf_transition("Draft", "Queued"))
		self.assertTrue(is_valid_ecf_transition("Queued", "Sending"))
		self.assertTrue(is_valid_ecf_transition("Sending", "Retrying"))
		self.assertTrue(is_valid_ecf_transition("Retrying", "Failed"))
		self.assertTrue(is_valid_ecf_transition("Failed", "Queued"))
		self.assertFalse(is_valid_ecf_transition("Accepted", "Sending"))
		self.assertFalse(is_valid_ecf_transition("Cancelled", "Queued"))
