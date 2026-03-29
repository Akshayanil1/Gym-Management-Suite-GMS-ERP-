# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""Whitelisted APIs for member operations."""

import frappe
from frappe import _


@frappe.whitelist()
def search_member(query: str) -> list[dict]:
	"""Search members by name, phone, email, or biometric ID.

	Args:
		query: Search string

	Returns:
		List of matching member dicts
	"""
	if not query or len(query) < 2:
		return []

	members = frappe.db.sql(
		"""
		SELECT
			name, member_name, phone, email, biometric_id,
			membership_status, current_plan, image,
			membership_expiry_date
		FROM `tabGym Member`
		WHERE
			member_name LIKE %(q)s
			OR phone LIKE %(q)s
			OR email LIKE %(q)s
			OR biometric_id LIKE %(q)s
			OR name LIKE %(q)s
		ORDER BY member_name
		LIMIT 20
		""",
		{"q": f"%{query}%"},
		as_dict=True,
	)

	return members


@frappe.whitelist()
def get_member_dashboard(member: str) -> dict:
	"""Get dashboard data for a specific member.

	Args:
		member: Gym Member ID

	Returns:
		Dict with member info, recent checkins, statistics
	"""
	if not frappe.db.exists("Gym Member", member):
		frappe.throw(_("Member {0} not found.").format(member))

	member_doc = frappe.get_doc("Gym Member", member)

	# Recent checkins
	recent_checkins = frappe.get_all(
		"Member Checkin",
		filters={"member": member},
		fields=["name", "checkin_time", "checkout_time", "method", "duration_minutes"],
		order_by="checkin_time desc",
		limit=10,
	)

	# Monthly checkin count
	from frappe.utils import getdate, get_first_day
	first_day = get_first_day(getdate())
	monthly_count = frappe.db.count(
		"Member Checkin",
		{"member": member, "checkin_time": [">=", first_day]},
	)

	return {
		"member": {
			"name": member_doc.name,
			"member_name": member_doc.member_name,
			"status": member_doc.membership_status,
			"plan": member_doc.current_plan,
			"expiry_date": str(member_doc.membership_expiry_date) if member_doc.membership_expiry_date else None,
			"checkin_count": member_doc.checkin_count,
			"image": member_doc.image,
		},
		"recent_checkins": recent_checkins,
		"monthly_checkins": monthly_count,
		"measurements": [
			{
				"date": str(m.measurement_date),
				"weight": m.weight_kg,
				"body_fat": m.body_fat_pct,
				"bmi": m.bmi,
			}
			for m in (member_doc.measurements or [])[-6:]  # Last 6 measurements
		],
	}
