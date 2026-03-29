# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""Whitelisted APIs for public website data."""

import frappe


@frappe.whitelist(allow_guest=True)
def get_active_plans() -> list[dict]:
	"""Get all active membership plans for the public pricing page."""
	plans = frappe.get_all(
		"Membership Plan",
		filters={"is_active": 1},
		fields=[
			"name", "plan_name", "plan_type", "duration_days",
			"amount", "description", "image", "is_featured",
			"includes_classes", "class_credits_per_month",
		],
		order_by="amount asc",
	)

	# Attach features for each plan
	for plan in plans:
		plan["features"] = frappe.get_all(
			"Plan Feature",
			filters={"parent": plan["name"]},
			fields=["feature", "included"],
			order_by="idx asc",
		)

	return plans


@frappe.whitelist(allow_guest=True)
def get_trainers() -> list[dict]:
	"""Get all active trainers for the public trainers page."""
	return frappe.get_all(
		"Gym Trainer",
		filters={"is_active": 1},
		fields=["name", "trainer_name", "specializations", "image", "bio"],
		order_by="trainer_name asc",
	)


@frappe.whitelist(allow_guest=True)
def get_gym_info() -> dict:
	"""Get public gym information for the website."""
	try:
		settings = frappe.get_cached_doc("Gym Settings")
		return {
			"gym_name": settings.gym_name,
			"gym_logo": settings.gym_logo,
			"tagline": settings.gym_tagline,
			"description": settings.gym_description,
		}
	except Exception:
		return {
			"gym_name": "Break & Build",
			"gym_logo": None,
			"tagline": "Transform Your Body. Transform Your Life.",
			"description": "",
		}


@frappe.whitelist(allow_guest=True)
def submit_contact(name: str, email: str, phone: str, message: str) -> dict:
	"""Handle contact form submission — creates a Lead in CRM."""
	lead = frappe.get_doc({
		"doctype": "Lead",
		"lead_name": name,
		"email_id": email,
		"mobile_no": phone,
		"notes": [{"note": message}],
		"source": "Website",
	})
	lead.insert(ignore_permissions=True)

	return {"status": "success", "message": "Thank you! We'll get back to you soon."}
