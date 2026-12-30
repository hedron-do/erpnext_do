from types import SimpleNamespace
from unittest import TestCase

from erpnext_do.tasks import build_ecf_idempotency_key, enqueue_ecf_after_submit
from erpnext_do.erpnext_do.doctype.dominican_ecf_submission.dominican_ecf_submission import is_valid_ecf_transition


class TestECFQueueHelpers(TestCase):
	def test_idempotency_key_is_stable_and_environment_specific(self):
		key = build_ecf_idempotency_key(
			"Company A",
			"Sales Invoice",
			"SINV-0001",
			"Test",
			"31",
			"E310000000001",
		)
		duplicate = build_ecf_idempotency_key(
			"Company A",
			"Sales Invoice",
			"SINV-0001",
			"Test",
			"31",
			"E310000000001",
		)
		production = build_ecf_idempotency_key(
			"Company A",
			"Sales Invoice",
			"SINV-0001",
			"Production",
			"31",
			"E310000000001",
		)
		self.assertEqual(key, duplicate)
		self.assertEqual(len(key), 64)
		self.assertNotEqual(key, production)

	def test_after_submit_hook_guard_ignores_draft_and_missing_fiscal_number(self):
		draft = SimpleNamespace(docstatus=0, doctype="Sales Invoice", name="SINV-1", company="Company A")
		missing = SimpleNamespace(docstatus=1, doctype="Sales Invoice", name="SINV-2", company="Company A", do_fiscal_document_code="31")
		self.assertIsNone(enqueue_ecf_after_submit(draft))
		self.assertIsNone(enqueue_ecf_after_submit(missing))

	def test_state_transition_matrix(self):
		self.assertTrue(is_valid_ecf_transition("Draft", "Queued"))
		self.assertTrue(is_valid_ecf_transition("Queued", "Sending"))
		self.assertTrue(is_valid_ecf_transition("Sending", "Retrying"))
		self.assertTrue(is_valid_ecf_transition("Retrying", "Failed"))
		self.assertTrue(is_valid_ecf_transition("Failed", "Queued"))
		self.assertFalse(is_valid_ecf_transition("Accepted", "Sending"))
		self.assertFalse(is_valid_ecf_transition("Cancelled", "Queued"))
