from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

import erpnext_do.report.dgii_reference_utils as dgii_reference_utils
from erpnext_do.report.dgii_reference_utils import attach_fiscal_document


class TestDGIIReferenceFiscalAttachment(TestCase):
	def test_attach_fiscal_document_overlay(self):
		invoice = SimpleNamespace(name="SINV-0001", do_fiscal_number="E310000000001")
		fiscal = SimpleNamespace(
			document_code="31",
			fiscal_number="E310000000001",
			accounting_state="Submitted",
			fiscal_state="Queued",
			dgii_state="Submitted",
			original_fiscal_document=None,
		)
		with patch.object(dgii_reference_utils.frappe, "db", SimpleNamespace(get_value=lambda *args, **kwargs: fiscal)):
			rows = attach_fiscal_document([invoice], "Sales Invoice")
		self.assertEqual(rows[0].do_fiscal_document_code, "31")
		self.assertEqual(rows[0].do_dgii_state, "Submitted")
		self.assertEqual(rows[0].do_accounting_state, "Submitted")
		self.assertEqual(rows[0].do_fiscal_state, "Queued")

	def test_attach_fiscal_document_fallback(self):
		invoice = SimpleNamespace(name="SINV-0002", do_fiscal_number="E310000000002", do_fiscal_document_code="31")
		with patch.object(dgii_reference_utils.frappe, "db", SimpleNamespace(get_value=lambda *args, **kwargs: None)):
			rows = attach_fiscal_document([invoice], "Sales Invoice")
		self.assertEqual(rows[0].do_fiscal_number, "E310000000002")
		self.assertEqual(rows[0].do_dgii_state, "Not Submitted")
