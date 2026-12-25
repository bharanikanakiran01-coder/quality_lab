import frappe


def execute():
	"""Fill Company on reports made before the field existed; the letter head prints it."""
	company = frappe.db.get_single_value("Global Defaults", "default_company")
	if company:
		frappe.db.set_value(
			"QL Test Report", {"company": ("is", "not set")}, "company", company, update_modified=False
		)
