# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""Whitelisted APIs for member check-in operations."""

import frappe
from frappe import _
from frappe.utils import now_datetime


@frappe.whitelist()
def manual_checkin(member: str, branch: str | None = None) -> dict:
	"""Quick check-in a member via desk or mobile web.

	Args:
		member: Gym Member ID
		branch: Optional branch for multi-branch setups

	Returns:
		dict with checkin record name and member details
	"""
	if not frappe.db.exists("Gym Member", member):
		frappe.throw(_("Member {0} not found.").format(member))

	member_doc = frappe.get_doc("Gym Member", member)

	if member_doc.membership_status != "Active":
		frappe.msgprint(
			_("Warning: Member {0} status is '{1}'. Check-in recorded anyway.").format(
				member_doc.member_name, member_doc.membership_status
			),
			indicator="orange",
		)

	checkin = frappe.get_doc(
		{
			"doctype": "Member Checkin",
			"member": member,
			"checkin_time": now_datetime(),
			"method": "Manual",
			"branch": branch,
		}
	)
	checkin.insert(ignore_permissions=True)

	return {
		"checkin": checkin.name,
		"member_name": member_doc.member_name,
		"status": member_doc.membership_status,
		"checkin_time": str(checkin.checkin_time),
	}


@frappe.whitelist()
def manual_checkout(checkin_name: str) -> dict:
	"""Check-out a member by updating their existing checkin record.

	Args:
		checkin_name: Member Checkin record name

	Returns:
		dict with duration in minutes
	"""
	checkin = frappe.get_doc("Member Checkin", checkin_name)
	checkin.checkout_time = now_datetime()
	checkin.save(ignore_permissions=True)

	return {
		"checkin": checkin.name,
		"duration_minutes": checkin.duration_minutes,
	}


@frappe.whitelist()
def get_checkin_history(member: str, limit: int = 20, offset: int = 0) -> list[dict]:
	"""Get check-in history for a member.

	Args:
		member: Gym Member ID
		limit: Number of records to return
		offset: Pagination offset

	Returns:
		List of checkin records
	"""
	checkins = frappe.get_all(
		"Member Checkin",
		filters={"member": member},
		fields=["name", "checkin_time", "checkout_time", "method", "duration_minutes", "device_id"],
		order_by="checkin_time desc",
		limit=int(limit),
		start=int(offset),
	)
	return checkins


@frappe.whitelist()
def biometric_checkin(biometric_id: str, device_id: str | None = None) -> dict:
	"""Process a biometric/RFID check-in.

	Args:
		biometric_id: The RFID tag or fingerprint ID
		device_id: Optional IoT device identifier

	Returns:
		dict with access decision and member info
	"""
	# Look up member by biometric ID
	member_name = frappe.db.get_value(
		"Gym Member",
		{"biometric_id": biometric_id},
		["name", "member_name", "membership_status"],
		as_dict=True,
	)

	if not member_name:
		return {
			"access": "denied",
			"reason": "unknown_biometric",
			"door_status": "deny",
		}

	if member_name.membership_status != "Active":
		return {
			"access": "denied",
			"reason": f"membership_{member_name.membership_status.lower()}",
			"member_name": member_name.member_name,
			"door_status": "deny",
		}

	# Create check-in record
	checkin = frappe.get_doc(
		{
			"doctype": "Member Checkin",
			"member": member_name.name,
			"checkin_time": now_datetime(),
			"method": "Biometric",
			"device_id": device_id,
		}
	)
	checkin.insert(ignore_permissions=True)
	frappe.db.commit()

	return {
		"access": "granted",
		"member_name": member_name.member_name,
		"checkin": checkin.name,
		"door_status": "unlock",
	}
