# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""UPI deep-link generation and billing APIs."""

import frappe
from frappe import _
from frappe.utils import now_datetime
from urllib.parse import quote


@frappe.whitelist()
def generate_upi_link(member: str, amount: float, payment_type: str = "Renewal") -> dict:
	"""Generate a UPI deep-link for payment.

	Args:
		member: Gym Member ID
		amount: Payment amount
		payment_type: Type of payment (Renewal, Class Drop-in, etc.)

	Returns:
		dict with UPI link and Payment Link Log name
	"""
	from break_and_build.gym_core.doctype.gym_settings.gym_settings import is_tier

	if not is_tier("Pro"):
		frappe.throw(_("UPI payment links require Pro tier or above."))

	settings = frappe.get_cached_doc("Gym Settings")

	if not settings.enable_upi or not settings.upi_vpa:
		frappe.throw(_("UPI payments are not configured. Go to Gym Settings to set up UPI."))

	member_doc = frappe.get_doc("Gym Member", member)

	# Build UPI deep-link (NPCI standard)
	txn_note = f"Gym-{payment_type}-{member_doc.name}"
	upi_link = (
		f"upi://pay?"
		f"pa={quote(settings.upi_vpa)}"
		f"&pn={quote(settings.upi_payee_name or settings.gym_name or 'Gym')}"
		f"&am={amount}"
		f"&cu=INR"
		f"&tn={quote(txn_note)}"
	)

	# Log the payment link
	log = frappe.get_doc(
		{
			"doctype": "Payment Link Log",
			"member": member,
			"amount": amount,
			"upi_link": upi_link,
			"payment_type": payment_type,
			"status": "Generated",
		}
	)
	log.insert(ignore_permissions=True)

	return {
		"upi_link": upi_link,
		"log": log.name,
		"amount": amount,
	}


@frappe.whitelist()
def get_payment_history(member: str, limit: int = 20, offset: int = 0) -> list[dict]:
	"""Get payment history for a member.

	Args:
		member: Gym Member ID
		limit: Number of records to return
		offset: Pagination offset

	Returns:
		List of payment records
	"""
	payments = frappe.get_all(
		"Payment Link Log",
		filters={"member": member},
		fields=["name", "amount", "payment_type", "status", "creation", "upi_link"],
		order_by="creation desc",
		limit=int(limit),
		start=int(offset),
	)

	# Map to a more display-friendly format
	result = []
	for p in payments:
		result.append(
			{
				"name": p.name,
				"amount": p.amount,
				"description": p.payment_type or "Membership Payment",
				"status": p.status if p.status in ("Paid", "Pending", "Failed") else "Paid",
				"payment_date": str(p.creation),
				"upi_link": p.upi_link,
			}
		)

	return result
