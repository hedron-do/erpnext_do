# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import hashlib
import os

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, get_site_path
from lxml import etree

from erpnext_do.erpnext_do.xmlschema.validator import validate_xml


class DominicanSupplierECF(Document):
	def validate(self):
		self.received_on = self.received_on or get_datetime()
		self.sender_rnc = "".join(ch for ch in str(self.sender_rnc or "") if ch.isdigit())
		self.validate_duplicate_document()
		self.compute_xml_hash()

	def validate_duplicate_document(self):
		duplicate = frappe.db.exists(
			"Dominican Supplier ECF",
			{
				"company": self.company,
				"sender_rnc": self.sender_rnc,
				"encf": self.encf,
				"name": ["!=", self.name],
			},
		)
		if duplicate:
			self.state = "Duplicate"
			frappe.throw("Duplicate supplier e-CF for company, sender RNC, and e-NCF")

	def compute_xml_hash(self):
		if not self.xml_attachment:
			frappe.throw("XML Attachment is required")
		file_doc = frappe.db.get_value(
			"File",
			{"file_url": self.xml_attachment},
			["name", "is_private", "file_name"],
			as_dict=True,
		)
		if not file_doc:
			frappe.throw("The attached XML file could not be found")
		if not file_doc.is_private:
			frappe.throw("Supplier e-CF XML attachments must be private")

		relative_path = self.xml_attachment.removeprefix("/private/files/")
		path = get_site_path("private", "files", relative_path)
		if not os.path.isfile(path):
			frappe.throw("The attached XML file is missing from private storage")
		with open(path, "rb") as source:
			xml_hash = hashlib.sha256(source.read()).hexdigest()
		duplicate_hash = frappe.db.exists(
			"Dominican Supplier ECF",
			{"xml_hash": xml_hash, "name": ["!=", self.name]},
		)
		if duplicate_hash:
			self.state = "Duplicate"
			frappe.throw("This supplier e-CF XML has already been received")
		self.xml_hash = xml_hash

	@frappe.whitelist()
	def validate_reference_xsd(self):
		if not self.xml_attachment:
			frappe.throw("XML Attachment is required")
		relative_path = self.xml_attachment.removeprefix("/private/files/")
		path = get_site_path("private", "files", relative_path)
		if not os.path.isfile(path):
			frappe.throw("The attached XML file is missing")
		with open(path, "rb") as source:
			xml = source.read()
		schema_name = f"e-CF {self.document_code}" if self.document_code not in ("32",) else "RFCE 32"
		try:
			valid, error = validate_xml(xml, schema_name)
		except ValueError:
			valid, error = False, f"Reference schema unavailable: {schema_name}"
		self.validation_status = "Valid" if valid else "Invalid"
		self.failure_message = "" if valid else error
		self.state = "Validated" if valid else "Rejected"
		self.db_update()
		return valid

	def _xml_text(self, root, local_name):
		values = root.xpath("//*[local-name()=$name]/text()", name=local_name)
		return values[0].strip() if values else ""

	@frappe.whitelist()
	def create_draft_purchase_invoice(self):
		if self.validation_status != "Valid":
			frappe.throw("Supplier e-CF must pass reference XSD validation before draft creation")
		if self.purchase_invoice:
			return self.purchase_invoice
		if not self.xml_attachment:
			frappe.throw("XML Attachment is required")

		relative_path = self.xml_attachment.removeprefix("/private/files/")
		path = get_site_path("private", "files", relative_path)
		parser = etree.XMLParser(resolve_entities=False, no_network=True)
		try:
			root = etree.parse(path, parser).getroot()
		except (OSError, etree.XMLSyntaxError) as exc:
			frappe.throw(f"Could not parse supplier e-CF XML: {exc}")

		rnc = self._xml_text(root, "RNCEmisor") or self.sender_rnc
		encf = self._xml_text(root, "eNCF") or self.encf
		supplier_name = self._xml_text(root, "RazonSocialEmisor")
		issue_date_text = self._xml_text(root, "FechaEmision")
		valid_until_text = self._xml_text(root, "FechaVencimientoSecuencia")

		supplier = frappe.db.get_value("Supplier", {"do_rnc": rnc}, "name")
		if not supplier:
			supplier = frappe.db.get_value("Supplier", {"tax_id": rnc}, "name")
		if not supplier:
			supplier_group = frappe.db.get_single_value("Buying Settings", "supplier_group")
			if supplier_group:
				is_group = frappe.db.get_value("Supplier Group", supplier_group, "is_group")
				if is_group:
					supplier_group = None
			if not supplier_group:
				supplier_group = frappe.db.get_value("Supplier Group", {"is_group": 0}, "name")
			if not supplier_group:
				frappe.throw("No non-group Supplier Group is available")
			supplier_doc = frappe.get_doc({
				"doctype": "Supplier",
				"supplier_name": supplier_name or f"Supplier RNC {rnc}",
				"supplier_group": supplier_group,
				"country": "Dominican Republic",
				"do_rnc": rnc,
				"tax_id": rnc,
			}).insert()
			supplier = supplier_doc.name

		posting_date = frappe.utils.today()
		try:
			if issue_date_text:
				posting_date = frappe.utils.getdate(issue_date_text, parse_day_first=True)
		except (TypeError, ValueError):
			pass

		valid_until = None
		try:
			if valid_until_text:
				valid_until = frappe.utils.getdate(valid_until_text, parse_day_first=True)
		except (TypeError, ValueError):
			pass

		invoice = frappe.get_doc({
			"doctype": "Purchase Invoice",
			"company": self.company,
			"supplier": supplier,
			"posting_date": posting_date,
			"bill_no": encf,
			"bill_date": posting_date,
			"do_fiscal_document_code": self.document_code,
			"do_fiscal_number": encf,
			"do_fiscal_valid_until": valid_until,
			"currency": frappe.db.get_value("Company", self.company, "default_currency") or "DOP",
			"items": [],
		})
		invoice.flags.ignore_mandatory = True
		invoice.insert()

		self.db_set("purchase_invoice", invoice.name, update_modified=False)
		self.db_set("supplier", supplier, update_modified=False)
		self.db_set("state", "Draft Purchase Invoice", update_modified=True)
		return invoice.name

	def _validate_commercial_permission(self):
		if not frappe.has_permission("Dominican Supplier ECF", "write", doc=self):
			frappe.throw("Not permitted to record a commercial supplier e-CF response", frappe.PermissionError)

	@frappe.whitelist()
	def mark_acknowledgement_not_sent(self):
		"""Record a local acknowledgement placeholder without claiming DGII/recipient transport."""
		self._validate_commercial_permission()
		self.db_set("acknowledgement_state", "Not Sent", update_modified=True)
		self.db_set("acknowledgement_reference", "", update_modified=False)
		self.db_set("acknowledgement_message", "No recipient or DGII acknowledgement transport was sent", update_modified=False)
		self.db_set("acknowledgement_received_on", None, update_modified=False)
		return "Acknowledgement remains Not Sent; no transport was sent"

	@frappe.whitelist()
	def accept_commercially(self):
		self._validate_commercial_permission()
		if self.commercial_state in ("Accepted", "Rejected"):
			frappe.throw("A commercial response has already been recorded")
		if self.state in ("Duplicate", "Rejected"):
			frappe.throw("Duplicate or rejected supplier e-CFs cannot be commercially accepted")
		self.db_set("commercial_state", "Accepted", update_modified=True)
		self.db_set("commercial_response_date", get_datetime(), update_modified=False)
		self.db_set("commercial_reason", "", update_modified=False)
		self.db_set("state", "Commercially Accepted", update_modified=False)
		return "Accepted locally; no DGII recipient transport was sent"

	@frappe.whitelist()
	def reject_commercially(self, reason=None):
		self._validate_commercial_permission()
		if self.commercial_state in ("Accepted", "Rejected"):
			frappe.throw("A commercial response has already been recorded")
		if not reason:
			frappe.throw("A commercial rejection reason is required")
		if self.state in ("Duplicate", "Rejected"):
			frappe.throw("Duplicate or rejected supplier e-CFs cannot be commercially rejected")
		self.db_set("commercial_state", "Rejected", update_modified=True)
		self.db_set("commercial_response_date", get_datetime(), update_modified=False)
		self.db_set("commercial_reason", reason, update_modified=False)
		self.db_set("state", "Commercially Rejected", update_modified=False)
		return "Rejected locally; no DGII recipient transport was sent"
