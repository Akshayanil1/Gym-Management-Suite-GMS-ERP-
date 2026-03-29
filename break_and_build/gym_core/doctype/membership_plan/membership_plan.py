# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MembershipPlan(Document):
	def validate(self):
		self.set_duration_days()
		self.ensure_item_exists()

	def set_duration_days(self):
		"""Auto-calculate duration for standard plan types."""
		duration_map = {
			"Monthly": 30,
			"Quarterly": 90,
			"Half-Yearly": 180,
			"Annual": 365,
		}
		if self.plan_type in duration_map:
			self.duration_days = duration_map[self.plan_type]
		elif self.plan_type == "Custom" and not self.duration_days:
			frappe.throw("Duration (Days) is required for Custom plan type.")

	def ensure_item_exists(self):
		"""Auto-create an ERPNext Item if not linked."""
		if not self.item:
			if frappe.db.exists("Item", {"item_name": self.plan_name, "item_group": "Services"}):
				self.item = frappe.db.get_value(
					"Item", {"item_name": self.plan_name, "item_group": "Services"}, "name"
				)
			else:
				item = frappe.get_doc({
					"doctype": "Item",
					"item_code": f"GYM-PLAN-{self.plan_name}",
					"item_name": self.plan_name,
					"item_group": "Services",
					"stock_uom": "Nos",
					"is_stock_item": 0,
					"include_item_in_manufacturing": 0,
					"standard_rate": self.amount,
					"description": f"Gym Membership Plan: {self.plan_name}",
				})
				item.insert(ignore_permissions=True)
				self.item = item.name
				frappe.msgprint(f"ERPNext Item '{item.name}' auto-created for this plan.", indicator="green")
