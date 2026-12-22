import frappe


FISCAL_ATTACHMENT_DOCTYPES = {
	"Dominican Fiscal Document",
	"Dominican Republic Settings",
	"Sales Invoice",
	"Purchase Invoice",
}


def enforce_private_fiscal_attachment(doc, method=None):
	"""Force sensitive Dominican fiscal attachments into private file storage."""
	if doc.attached_to_doctype in FISCAL_ATTACHMENT_DOCTYPES:
		if not doc.is_private:
			doc.is_private = 1
			if doc.file_url and doc.file_url.startswith("/files/"):
				doc.handle_is_private_changed()
