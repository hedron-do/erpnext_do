# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import re

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, getdate


class NCFRange(Document):
	def validate(self):
		self._validate_identifier_format()
		self._validate_numbers()
		self._validate_overlap()
		self._validate_cancellation()
		self._update_stock_status()

	def _validate_identifier_format(self):
		code = str(self.fiscal_document_code or "").strip()
		if not re.fullmatch(r"[0-9]{2}", code):
			frappe.throw("Fiscal Document Code must be exactly two digits")
		prefix = re.sub(r"\s+", "", str(self.prefix or "")).upper()
		if not re.fullmatch(r"[A-Z0-9]+", prefix):
			frappe.throw("Prefix must contain only letters and digits")
		if len(prefix) > 20:
			frappe.throw("Prefix is too long")
		self.fiscal_document_code = code
		self.prefix = prefix

	def _validate_numbers(self):
		if self.start_number < 1:
			frappe.throw("Start Number must be at least 1")
		if self.end_number < self.start_number:
			frappe.throw("End Number cannot be lower than Start Number")
		if not self.current_number:
			self.current_number = self.start_number
		if self.current_number < self.start_number or self.current_number > self.end_number:
			frappe.throw("Current Number must be within the configured range")

	def _validate_overlap(self):
		filters = {
			"company": self.company,
			"fiscal_document_code": self.fiscal_document_code,
			"prefix": self.prefix,
			"name": ["!=", self.name],
			"disabled": 0,
		}
		candidate_names = frappe.get_all("NCF Range", filters=filters, pluck="name")
		for candidate_name in candidate_names:
			candidate = frappe.get_doc("NCF Range", candidate_name)
			if candidate.start_number <= self.end_number and candidate.end_number >= self.start_number:
				frappe.throw(
					f"This range overlaps NCF Range {candidate.name} for company {self.company}"
				)

	def _validate_cancellation(self):
		if bool(self.cancelled_from) != bool(self.cancelled_to):
			frappe.throw("Cancelled From and Cancelled To must both be set")
		if self.cancelled_from and self.cancelled_to:
			if self.cancelled_from < self.start_number or self.cancelled_to > self.end_number:
				frappe.throw("Cancellation range must be inside the approved range")
			if self.cancelled_to < self.cancelled_from:
				frappe.throw("Cancelled To cannot be lower than Cancelled From")

	def _update_stock_status(self):
		remaining = self.remaining_quantity()
		self.remaining_quantity_field = remaining
		self.low_stock = 1 if remaining <= (self.alert_threshold or 0) else 0

	@frappe.whitelist()
	def allocate(self):
		if not frappe.has_permission("NCF Range", "write", doc=self):
			frappe.throw("Not permitted to allocate from this NCF Range", frappe.PermissionError)

		frappe.db.sql(
			"SELECT name FROM `tabNCF Range` WHERE name=%s FOR UPDATE",
			self.name,
		)
		latest = frappe.get_doc("NCF Range", self.name)

		if latest.disabled:
			frappe.throw("This NCF Range is disabled")
		if latest.valid_until and getdate(latest.valid_until) < getdate():
			frappe.throw("This NCF Range expired on {0}".format(latest.valid_until))
		if latest.current_number > latest.end_number:
			frappe.throw("This NCF Range is exhausted")

		allocated_number = latest.current_number
		latest.db_set("current_number", allocated_number + 1, update_modified=False)
		latest.current_number = allocated_number + 1
		latest.db_set("last_allocated", get_datetime(), update_modified=False)
		remaining = latest.remaining_quantity()
		latest.db_set("remaining_quantity_field", remaining, update_modified=False)
		latest.db_set("low_stock", 1 if remaining <= (latest.alert_threshold or 0) else 0, update_modified=False)

		return "{0}{1:010d}".format(latest.prefix, allocated_number)

	def remaining_quantity(self):
		return max(0, self.end_number - self.current_number + 1)
