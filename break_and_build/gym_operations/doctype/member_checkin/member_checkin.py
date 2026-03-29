# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import time_diff_in_seconds


class MemberCheckin(Document):
	def after_insert(self):
		self.increment_checkin_count()

	def before_save(self):
		self.calculate_duration()

	def validate(self):
		self.validate_active_membership()

	def validate_active_membership(self):
		"""Warn if member doesn't have an active membership (don't block for manual override)."""
		if self.member:
			status = frappe.db.get_value("Gym Member", self.member, "membership_status")
			if status and status != "Active":
				frappe.msgprint(
					f"Warning: Member {self.member} has status '{status}'. Check-in recorded anyway.",
					indicator="orange",
				)

	def increment_checkin_count(self):
		"""Increment the total check-in count on the Gym Member record."""
		if self.member:
			frappe.db.set_value(
				"Gym Member",
				self.member,
				"checkin_count",
				frappe.db.get_value("Gym Member", self.member, "checkin_count") + 1,
			)

	def calculate_duration(self):
		"""Calculate duration in minutes if both check-in and check-out times are set."""
		if self.checkin_time and self.checkout_time:
			diff = time_diff_in_seconds(self.checkout_time, self.checkin_time)
			self.duration_minutes = max(0, int(diff / 60))
