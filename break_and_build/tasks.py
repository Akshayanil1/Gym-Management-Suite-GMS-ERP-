# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""Scheduled background tasks for Break & Build Gym ERP."""

import frappe
from frappe.utils import today, add_days, date_diff, now_datetime


def send_renewal_reminders():
	"""Daily task: Send WhatsApp renewal reminders to members expiring in 7, 3, or 1 day(s).

	Generates UPI deep-links and dispatches via WhatsApp Cloud API (Pro+ tier).
	"""
	from break_and_build.gym_core.doctype.gym_settings.gym_settings import is_tier

	if not is_tier("Pro"):
		return

	settings = frappe.get_cached_doc("Gym Settings")
	if not settings.enable_whatsapp or not settings.enable_upi:
		return

	reminder_days = [7, 3, 1]

	for days in reminder_days:
		target_date = add_days(today(), days)
		members = frappe.get_all(
			"Gym Member",
			filters={
				"membership_status": "Active",
				"membership_expiry_date": target_date,
				"phone": ["is", "set"],
			},
			fields=["name", "member_name", "phone", "current_plan", "membership_expiry_date"],
		)

		for member_data in members:
			try:
				# Get plan amount
				amount = frappe.db.get_value("Membership Plan", member_data.current_plan, "amount")
				if not amount:
					continue

				# Generate UPI link
				from break_and_build.integrations.upi import generate_upi_deep_link
				upi_link = generate_upi_deep_link(
					amount=amount,
					member_name=member_data.member_name,
					member_id=member_data.name,
					payment_type="Renewal",
				)

				# Log the payment link
				frappe.get_doc({
					"doctype": "Payment Link Log",
					"member": member_data.name,
					"amount": amount,
					"upi_link": upi_link,
					"payment_type": "Renewal",
					"status": "Sent",
					"sent_via": "WhatsApp",
					"sent_at": now_datetime(),
				}).insert(ignore_permissions=True)

				# Send WhatsApp message
				if settings.enable_whatsapp:
					from break_and_build.integrations.whatsapp import send_renewal_reminder
					member_doc = frappe.get_doc("Gym Member", member_data.name)
					send_renewal_reminder(member_doc, upi_link, days)

			except Exception:
				frappe.log_error(
					title=f"Renewal Reminder Failed: {member_data.name}",
					message=frappe.get_traceback(),
				)

	frappe.db.commit()


def expire_memberships():
	"""Daily task: Auto-set membership status to 'Expired' for members past their expiry date."""
	expired = frappe.get_all(
		"Gym Member",
		filters={
			"membership_status": "Active",
			"membership_expiry_date": ["<", today()],
		},
		pluck="name",
	)

	for member_name in expired:
		frappe.db.set_value("Gym Member", member_name, "membership_status", "Expired")

	if expired:
		frappe.db.commit()
		frappe.logger().info(f"Expired {len(expired)} membership(s).")


def auto_checkout_members():
	"""Hourly task: Auto-checkout members who haven't scanned out after 4 hours."""
	from frappe.utils import add_to_date

	cutoff = add_to_date(now_datetime(), hours=-4)

	open_checkins = frappe.get_all(
		"Member Checkin",
		filters={
			"checkout_time": ["is", "not set"],
			"checkin_time": ["<", cutoff],
		},
		pluck="name",
	)

	for checkin_name in open_checkins:
		frappe.db.set_value("Member Checkin", checkin_name, {
			"checkout_time": now_datetime(),
			"duration_minutes": 240,  # 4h cap
		})

	if open_checkins:
		frappe.db.commit()
		frappe.logger().info(f"Auto-checked-out {len(open_checkins)} member(s).")


def run_churn_prediction():
	"""Daily task: Run ML churn prediction model (Enterprise tier).

	Requires scikit-learn to be installed.
	"""
	from break_and_build.gym_core.doctype.gym_settings.gym_settings import is_tier

	if not is_tier("Enterprise"):
		return

	settings = frappe.get_cached_doc("Gym Settings")
	if not settings.enable_churn_prediction:
		return

	try:
		from break_and_build.gym_intelligence.ml.churn_model import predict_churn
		predict_churn()
	except ImportError:
		frappe.log_error(
			title="Churn Prediction Error",
			message="scikit-learn is not installed. Run: pip install scikit-learn",
		)
	except Exception:
		frappe.log_error(
			title="Churn Prediction Error",
			message=frappe.get_traceback(),
		)
