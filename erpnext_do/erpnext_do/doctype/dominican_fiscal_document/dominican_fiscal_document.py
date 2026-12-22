# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DominicanFiscalDocument(Document):
	def validate(self):
		self.validate_source_document()
		self.validate_unique_fiscal_number()
		self.validate_state_separation()

	def validate_source_document(self):
		if not frappe.db.exists(self.source_doctype, self.source_docname):
			frappe.throw("Source document {0} does not exist".format(self.source_docname))

		meta = frappe.get_meta(self.source_doctype)
		if meta.has_field("company"):
			source_company = frappe.db.get_value(self.source_doctype, self.source_docname, "company")
			if source_company != self.company:
				frappe.throw("Source document company does not match the fiscal document company")

	def validate_unique_fiscal_number(self):
		duplicate = frappe.db.exists(
			"Dominican Fiscal Document",
			{
				"company": self.company,
				"document_code": self.document_code,
				"fiscal_number": self.fiscal_number,
				"name": ["!=", self.name],
			},
		)
		if duplicate:
			frappe.throw("Fiscal number already exists for this company and document code")

	def validate_state_separation(self):
		if self.dgii_state == "Accepted" and self.accounting_state == "Cancelled":
			frappe.throw("An accepted fiscal document cannot be represented as a cancelled ERP document")
