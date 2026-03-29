# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""Whitelisted APIs for class operations."""

import frappe
from frappe import _
from frappe.utils import now_datetime, getdate, add_days


@frappe.whitelist()
def book_class(class_schedule: str, member: str) -> dict:
	"""Book a member into a class.

	Args:
		class_schedule: Class Schedule record name
		member: Gym Member ID

	Returns:
		dict with booking confirmation
	"""
	schedule = frappe.get_doc("Class Schedule", class_schedule)
	schedule.book_member(member)

	return {
		"status": "booked",
		"class_name": schedule.class_name,
		"start_time": str(schedule.start_time),
		"price": schedule.current_price,
	}


@frappe.whitelist(allow_guest=True)
def get_public_classes(start_date: str | None = None, days: int = 7) -> list[dict]:
	"""Get upcoming class schedule for public website display.

	Args:
		start_date: Start date (defaults to today)
		days: Number of days to fetch (default 7)

	Returns:
		List of upcoming classes
	"""
	if not start_date:
		start_date = getdate()
	end_date = add_days(start_date, days)

	classes = frappe.db.sql(
		"""
		SELECT
			cs.name, cs.class_name, cs.start_time, cs.end_time,
			cs.capacity, cs.booked_count, cs.available_slots,
			cs.current_price, cs.status,
			gt.trainer_name, gt.image AS trainer_image,
			ct.description AS class_description, ct.image AS class_image
		FROM `tabClass Schedule` cs
		LEFT JOIN `tabGym Trainer` gt ON gt.name = cs.trainer
		LEFT JOIN `tabClass Type` ct ON ct.name = cs.class_type
		WHERE cs.start_time BETWEEN %(start)s AND %(end)s
			AND cs.status = 'Scheduled'
		ORDER BY cs.start_time ASC
		""",
		{"start": start_date, "end": end_date},
		as_dict=True,
	)

	return classes
