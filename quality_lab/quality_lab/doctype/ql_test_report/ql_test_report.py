import frappe
from frappe.model.document import Document


class QLTestReport(Document):
    def validate(self):
        if not self.company:
            self.company = frappe.defaults.get_user_default("Company")

        for row in self.readings:
            row.result = self.get_result(row)

        results = [row.result for row in self.readings]
        if not results or "Pending" in results:
            self.overall_result = "Pending"
        elif "Fail" in results:
            self.overall_result = "Fail"
        else:
            self.overall_result = "Pass"

    def get_result(self, row):
        text = str(row.reading or "").strip()
        if not text:
            return "Pending"
        try:
            value = float(text)
        except ValueError:
            frappe.throw(f"Row {row.idx}: Reading must be a number")
        return "Pass" if row.min_value <= value <= row.max_value else "Fail"

    def before_submit(self):
        if self.overall_result == "Pending":
            frappe.throw("Enter all readings before submitting")

    def on_submit(self):
        frappe.db.set_value("QL Sample", self.sample, "status", "Completed")

    def on_cancel(self):
        frappe.db.set_value("QL Sample", self.sample, "status", "Received")
