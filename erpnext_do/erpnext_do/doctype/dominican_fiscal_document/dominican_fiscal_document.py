# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from erpnext_do.erpnext_do.utils.dominican import (
	normalize_dominican_document_code,
	normalize_dominican_fiscal_number,
)


class DominicanFiscalDocument(Document):
	def validate(self):
		self.validate_source_document()
		self.validate_identifier_format()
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

	def validate_identifier_format(self):
		document_code = normalize_dominican_document_code(self.document_code)
		if not document_code:
			frappe.throw("Fiscal Document Code must be exactly two digits")
		self.document_code = document_code

		fiscal_number = normalize_dominican_fiscal_number(self.fiscal_number)
		if not fiscal_number:
			frappe.throw("Fiscal Number is required")
		if len(fiscal_number) > 50:
			frappe.throw("Fiscal Number is too long")
		self.fiscal_number = fiscal_number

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
