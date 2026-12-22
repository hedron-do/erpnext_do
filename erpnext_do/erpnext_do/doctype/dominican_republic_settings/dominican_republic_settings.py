# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DominicanRepublicSettings(Document):
	def validate(self):
		self._validate_environment()

	def _validate_environment(self):
		if self.environment == "Production":
			if not self.enable_production:
				frappe.throw("Production is disabled. Enable it only after certification approval.")
			if not self.certificate_attachment:
				frappe.throw("A certificate attachment is required before production enablement.")

		if self.enable_localization and not self.company:
			frappe.throw("A Company is required to enable Dominican localization.")
