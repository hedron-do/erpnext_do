app_name = "erpnext_do"
app_title = "Erpnext Do"
app_publisher = "Hedron SRL"
app_description = "."
app_email = "info@hedron.do"
app_license = "GPL-3.0-only"

# Apps
# ------------------

required_apps = ["frappe/erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "erpnext_do",
# 		"logo": "/assets/erpnext_do/logo.png",
# 		"title": "Erpnext Do",
# 		"route": "/erpnext_do",
# 		"has_permission": "erpnext_do.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `erpnext_do/dock/erpnext_do/erpnext_do.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/erpnext_do/css/erpnext_do.css"
# app_include_js = "/assets/erpnext_do/js/erpnext_do.js"

# include js, css files in header of web template
# web_include_css = "/assets/erpnext_do/css/erpnext_do.css"
# web_include_js = "/assets/erpnext_do/js/erpnext_do.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "erpnext_do/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "erpnext_do/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "erpnext_do.utils.jinja_methods",
# 	"filters": "erpnext_do.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "erpnext_do.install.before_install"
after_install = "erpnext_do.custom_fields.setup_custom_fields"
after_migrate = "erpnext_do.custom_fields.setup_custom_fields"
# after_install = "erpnext_do.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "erpnext_do.uninstall.before_uninstall"
# after_uninstall = "erpnext_do.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "erpnext_do.utils.before_app_install"
# after_app_install = "erpnext_do.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "erpnext_do.utils.before_app_uninstall"
# after_app_uninstall = "erpnext_do.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "erpnext_do.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "erpnext_do.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "erpnext_do.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["erpnext_do.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"File": {
		"before_insert": "erpnext_do.file_events.enforce_private_fiscal_attachment",
	},
	"Sales Invoice": {
		"on_submit": "erpnext_do.tasks.enqueue_ecf_after_submit",
	},
	"Purchase Invoice": {
		"on_submit": "erpnext_do.tasks.enqueue_ecf_after_submit",
	},
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	"hourly": [
		"erpnext_do.tasks.process_ecf_queue",
	],
}

# Testing
# -------

# before_tests = "erpnext_do.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "erpnext_do.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "erpnext_do.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "erpnext_do.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["erpnext_do.utils.before_request"]
# after_request = ["erpnext_do.utils.after_request"]

# Job Events
# ----------
# before_job = ["erpnext_do.utils.before_job"]
# after_job = ["erpnext_do.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"erpnext_do.auth.validate"
# ]

# on_social_login = "erpnext_do.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

custom_fields = {
	"Sales Invoice": [
		{"fieldname":"do_fiscal_document_code","label":"Fiscal Document Code","fieldtype":"Data","insert_after":"naming_series"},
		{"fieldname":"do_fiscal_number","label":"Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_document_code","description":"Assigned NCF/e-NCF fiscal number"},
		{"fieldname":"do_fiscal_valid_until","label":"Fiscal Valid Until","fieldtype":"Date","insert_after":"do_fiscal_number"},
		{"fieldname":"do_original_fiscal_number","label":"Original Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_valid_until"},
		{"fieldname":"do_qr_url","label":"Fiscal QR URL","fieldtype":"Small Text","insert_after":"do_original_fiscal_number","read_only":1},
		{"fieldname":"do_security_code","label":"Fiscal Security Code","fieldtype":"Data","insert_after":"do_qr_url","read_only":1},
		{"fieldname":"do_dgii_state","label":"DGII State","fieldtype":"Select","options":"\nNot Submitted\nQueued\nSubmitted\nAccepted\nRejected\nContingency\nCancelled","default":"Not Submitted","insert_after":"do_security_code","read_only":1},
	],
	"Purchase Invoice": [
		{"fieldname":"do_fiscal_document_code","label":"Fiscal Document Code","fieldtype":"Data","insert_after":"naming_series"},
		{"fieldname":"do_fiscal_number","label":"Supplier Fiscal Number","fieldtype":"Data","insert_after":"do_fiscal_document_code"},
		{"fieldname":"do_fiscal_valid_until","label":"Fiscal Valid Until","fieldtype":"Date","insert_after":"do_fiscal_number"},
		{"fieldname":"do_good_type","label":"Dominican Goods/Services Type","fieldtype":"Select","options":"\n01 - Personal Expenses\n02 - Work, Supplies and Services\n03 - Rentals\n04 - Fixed Assets\n05 - Representation Expenses\n06 - Other Admissible Deductions\n07 - Financial Expenses\n08 - Extraordinary Expenses\n09 - Cost of Sales\n10 - Acquisitions of Assets\n11 - Insurance","insert_after":"do_fiscal_valid_until"},
	],
}

