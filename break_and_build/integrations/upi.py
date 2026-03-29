# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""UPI deep-link generation utilities."""

from urllib.parse import quote

import frappe


def generate_upi_deep_link(
	amount: float,
	member_name: str,
	member_id: str,
	payment_type: str = "Renewal",
) -> str:
	"""Generate a NPCI-compliant UPI deep-link string.

	UPI URL format: upi://pay?pa=VPA&pn=PayeeName&am=Amount&cu=INR&tn=Note

	Args:
		amount: Payment amount in INR
		member_name: Display name (for transaction note)
		member_id: Gym Member ID (for reference)
		payment_type: Type of payment

	Returns:
		UPI deep-link URL string
	"""
	settings = frappe.get_cached_doc("Gym Settings")

	vpa = settings.upi_vpa
	payee = settings.upi_payee_name or settings.gym_name or "Gym"

	if not vpa:
		frappe.throw("UPI VPA not configured in Gym Settings.")

	txn_note = f"{payment_type}-{member_id}"

	return (
		f"upi://pay?"
		f"pa={quote(vpa)}"
		f"&pn={quote(payee)}"
		f"&am={amount:.2f}"
		f"&cu=INR"
		f"&tn={quote(txn_note)}"
	)
