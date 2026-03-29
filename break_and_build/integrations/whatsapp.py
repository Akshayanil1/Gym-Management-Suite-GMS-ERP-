# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""WhatsApp Cloud API integration for Break & Build Gym ERP."""

import frappe
import json
import requests
from frappe import _


def send_whatsapp_message(phone: str, template_name: str, components: list, member: str | None = None) -> dict:
	"""Send a WhatsApp template message via Meta Cloud API.

	Args:
		phone: Recipient phone number (with country code, no +)
		template_name: Approved WhatsApp template name
		components: Template component parameters
		member: Optional Gym Member ID for logging

	Returns:
		dict with API response
	"""
	settings = frappe.get_cached_doc("Gym Settings")

	if not settings.enable_whatsapp:
		frappe.throw(_("WhatsApp notifications are not enabled."))

	token = settings.get_password("whatsapp_api_token")
	phone_id = settings.whatsapp_phone_id

	if not token or not phone_id:
		frappe.throw(_("WhatsApp API credentials are not configured in Gym Settings."))

	# Clean phone number (remove spaces, dashes, +)
	clean_phone = phone.replace(" ", "").replace("-", "").replace("+", "")
	if not clean_phone.startswith("91"):
		clean_phone = f"91{clean_phone}"

	url = f"https://graph.facebook.com/v20.0/{phone_id}/messages"

	payload = {
		"messaging_product": "whatsapp",
		"to": clean_phone,
		"type": "template",
		"template": {
			"name": template_name,
			"language": {"code": "en"},
			"components": components,
		},
	}

	headers = {
		"Authorization": f"Bearer {token}",
		"Content-Type": "application/json",
	}

	response_status = 0
	response_body = {}

	try:
		response = requests.post(url, headers=headers, json=payload, timeout=30)
		response_status = response.status_code
		response_body = response.json()
	except requests.exceptions.RequestException as e:
		response_body = {"error": str(e)}
		frappe.log_error(
			title="WhatsApp API Error",
			message=f"Failed to send WhatsApp message to {clean_phone}: {e}",
		)

	# Log the API call
	frappe.get_doc({
		"doctype": "WhatsApp Log",
		"member": member,
		"phone": clean_phone,
		"template_name": template_name,
		"payload": json.dumps(payload),
		"response_status": response_status,
		"response_body": json.dumps(response_body),
	}).insert(ignore_permissions=True)

	return {
		"status": response_status,
		"body": response_body,
	}


def send_renewal_reminder(member_doc, upi_link: str, days_remaining: int):
	"""Send a renewal reminder via WhatsApp with UPI payment link.

	Args:
		member_doc: Gym Member document
		upi_link: Generated UPI deep-link
		days_remaining: Days until membership expires
	"""
	if not member_doc.phone:
		return

	components = [
		{
			"type": "body",
			"parameters": [
				{"type": "text", "text": member_doc.member_name},
				{"type": "text", "text": str(days_remaining)},
				{"type": "text", "text": upi_link},
			],
		}
	]

	send_whatsapp_message(
		phone=member_doc.phone,
		template_name="gym_renewal_reminder",
		components=components,
		member=member_doc.name,
	)
