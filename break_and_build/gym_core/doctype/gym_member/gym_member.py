# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import today, date_diff, flt


class GymMember(Document):
	def validate(self):
		self.calculate_bmi()
		self.set_membership_dates()

	def before_save(self):
		self.create_customer_if_not_exists()

	def calculate_bmi(self):
		"""Calculate BMI for the latest measurement row."""
		if not self.measurements:
			return
		for row in self.measurements:
			if row.weight_kg and row.height_cm and row.height_cm > 0:
				height_m = flt(row.height_cm) / 100
				row.bmi = round(flt(row.weight_kg) / (height_m ** 2), 1)

	def set_membership_dates(self):
		"""Set expiry date based on selected plan if start date is set."""
		if self.current_plan and self.membership_start_date and not self.membership_expiry_date:
			duration = frappe.db.get_value("Membership Plan", self.current_plan, "duration_days")
			if duration:
				from frappe.utils import add_days
				self.membership_expiry_date = add_days(self.membership_start_date, duration)

		# Auto-set start date to today if plan is selected but no start date
		if self.current_plan and not self.membership_start_date:
			self.membership_start_date = today()

		# Set status based on expiry
		if self.membership_expiry_date and self.membership_status == "Active":
			if date_diff(self.membership_expiry_date, today()) < 0:
				self.membership_status = "Expired"

	def create_customer_if_not_exists(self):
		"""Auto-create an ERPNext Customer linked to this member."""
		if self.customer:
			return

		existing = frappe.db.get_value("Customer", {"customer_name": self.member_name, "customer_group": "Individual"})
		if existing:
			self.customer = existing
			return

		customer = frappe.get_doc({
			"doctype": "Customer",
			"customer_name": self.member_name,
			"customer_type": "Individual",
			"customer_group": "Individual",
			"territory": frappe.db.get_single_value("Selling Settings", "territory") or "All Territories",
			"mobile_no": self.phone,
			"email_id": self.email,
		})
		customer.insert(ignore_permissions=True)
		self.customer = customer.name
		frappe.msgprint(
			_("ERPNext Customer {0} created").format(
				frappe.bold(customer.name)
			),
			indicator="green",
		)

	def create_invoice(self):
		"""Create a Sales Invoice for the current membership plan."""
		if not self.current_plan or not self.customer:
			frappe.throw(_("Please set a Membership Plan and ensure a Customer is linked."))

		plan = frappe.get_doc("Membership Plan", self.current_plan)

		invoice = frappe.get_doc({
			"doctype": "Sales Invoice",
			"customer": self.customer,
			"due_date": today(),
			"items": [{
				"item_code": plan.item,
				"qty": 1,
				"rate": plan.amount,
				"description": f"Gym Membership: {plan.plan_name}",
			}],
		})
		invoice.insert(ignore_permissions=True)
		invoice.submit()

		frappe.msgprint(
			_("Sales Invoice {0} created and submitted").format(
				frappe.utils.get_link_to_form("Sales Invoice", invoice.name)
			),
			indicator="green",
		)
		return invoice.name
