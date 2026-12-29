# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_to_date, now_datetime


class DominicanECFSubmission(Document):
	def validate(self):
		self.validate_company_and_source()
		self.validate_idempotency_key()
		self.validate_duplicate_document()

	def validate_company_and_source(self):
		fiscal_document = frappe.db.get_value(
			"Dominican Fiscal Document",
			self.fiscal_document,
			["company", "source_doctype", "source_docname", "xml_attachment"],
			as_dict=True,
		)
		if not fiscal_document:
			frappe.throw("Fiscal Document is required")
		if fiscal_document.company != self.company:
			frappe.throw("Submission company does not match the fiscal document company")
		if fiscal_document.source_doctype != self.source_doctype or str(fiscal_document.source_docname) != str(self.source_docname):
			frappe.throw("Submission source document does not match the fiscal document")

	@frappe.whitelist()
	def queue_submission(self):
		if self.state not in ("Draft", "Queued", "Retrying"):
			frappe.throw("Only Draft, Queued, or Retrying submissions can be queued")
		settings = frappe.db.get_value("Dominican Republic Settings", {"company": self.company}, ["enable_production", "environment"], as_dict=True)
		if self.environment == "Production" and (not settings or not settings.enable_production):
			frappe.throw("Production e-CF submission is disabled")
		self.db_set("state", "Queued", update_modified=False)
		return self.name

	@frappe.whitelist()
	def process_submission(self):
		if self.state not in ("Queued", "Retrying"):
			return False
		if self.attempts >= self.max_attempts:
			self.db_set("state", "Failed", update_modified=True)
			self.db_set("error_message", "Maximum attempts reached", update_modified=False)
			return False

		settings = frappe.db.get_value("Dominican Republic Settings", {"company": self.company}, ["enable_localization", "enable_production", "environment"], as_dict=True)
		attempted_at = now_datetime()
		attempts = self.attempts + 1
		self.db_set("attempts", attempts, update_modified=False)
		self.db_set("last_attempt", attempted_at, update_modified=False)
		self.db_set("state", "Sending", update_modified=False)

		if not settings or not settings.enable_localization:
			error = "Dominican localization is not enabled"
		elif self.environment == "Production" and not settings.enable_production:
			error = "Production e-CF submission is disabled"
		else:
			error = "DGII submission transport is not configured; no network request was made"

		if attempts < self.max_attempts:
			self.db_set("state", "Retrying", update_modified=False)
			self.db_set("next_retry", add_to_date(attempted_at, minutes=5 * attempts), update_modified=False)
		else:
			self.db_set("state", "Failed", update_modified=True)
			self.db_set("next_retry", None, update_modified=False)
		self.db_set("error_message", error, update_modified=False)
		return False

	def validate_idempotency_key(self):
		if not self.idempotency_key:
			frappe.throw("Idempotency Key is required")

	def validate_duplicate_document(self):
		duplicate = frappe.db.exists(
			"Dominican ECF Submission",
			{
				"company": self.company,
				"fiscal_document": self.fiscal_document,
				"environment": self.environment,
				"name": ["!=", self.name],
			},
		)
		if duplicate:
			frappe.throw("A submission already exists for this fiscal document and environment")
