# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime, add_to_date, flt, time_diff_in_hours


class ClassSchedule(Document):
	def validate(self):
		self.set_end_time()
		self.update_booking_counts()
		self.calculate_dynamic_price()

	def on_load(self):
		self.calculate_dynamic_price()

	def set_end_time(self):
		"""Auto-set end time based on class type duration if not set."""
		if self.class_type and self.start_time and not self.end_time:
			duration = frappe.db.get_value("Class Type", self.class_type, "default_duration_minutes") or 60
			self.end_time = add_to_date(self.start_time, minutes=duration)

	def update_booking_counts(self):
		"""Recalculate booked count and available slots from bookings table."""
		active_bookings = [
			b for b in (self.bookings or [])
			if b.status in ("Booked", "Attended")
		]
		self.booked_count = len(active_bookings)
		self.available_slots = max(0, (self.capacity or 0) - self.booked_count)

	def calculate_dynamic_price(self):
		"""Dynamic pricing: +35% if >80% booked AND within 48h of start time.

		This implements the surge pricing algorithm from the architecture plan.
		"""
		if not self.class_type:
			return

		base_price = frappe.db.get_value("Class Type", self.class_type, "base_drop_in_price") or 0
		self.current_price = base_price

		if not self.capacity or self.capacity == 0:
			return

		booked_pct = flt(self.booked_count) / flt(self.capacity) * 100

		if booked_pct > 80 and self.start_time:
			hours_until_class = time_diff_in_hours(self.start_time, now_datetime())
			if 0 < hours_until_class <= 48:
				# Apply 35% surge
				self.current_price = flt(base_price) * 1.35
				frappe.msgprint(
					_(
						"Surge pricing applied: {0}% booked, {1:.0f}h until class. "
						"Price increased by 35% from {2} to {3}"
					).format(
						int(booked_pct),
						hours_until_class,
						frappe.format_value(base_price, {"fieldtype": "Currency"}),
						frappe.format_value(self.current_price, {"fieldtype": "Currency"}),
					),
					indicator="orange",
					alert=True,
				)

	@frappe.whitelist()
	def book_member(self, member):
		"""Book a member into this class."""
		if self.available_slots <= 0:
			frappe.throw(_("This class is fully booked."))

		# Check for duplicate booking
		for booking in (self.bookings or []):
			if booking.member == member and booking.status in ("Booked", "Attended"):
				frappe.throw(_("Member {0} is already booked for this class.").format(member))

		# Verify active membership
		status = frappe.db.get_value("Gym Member", member, "membership_status")
		if status != "Active":
			frappe.throw(_("Member {0} does not have an active membership.").format(member))

		self.append("bookings", {
			"member": member,
			"booking_time": now_datetime(),
			"status": "Booked",
			"amount_charged": self.current_price,
		})
		self.save()

		frappe.msgprint(_("Member booked successfully!"), indicator="green")
		return True
