# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class GymSettings(Document):
	def validate(self):
		self.validate_tier_features()

	def validate_tier_features(self):
		"""Ensure features match the selected tier."""
		if self.tier == "Basic":
			if self.enable_whatsapp:
				frappe.throw("WhatsApp integration requires Pro or Enterprise tier.")
			if self.enable_upi:
				frappe.throw("UPI integration requires Pro or Enterprise tier.")
			if self.enable_mqtt:
				frappe.throw("IoT/MQTT integration requires Enterprise tier.")
			if self.enable_churn_prediction:
				frappe.throw("Churn Prediction requires Enterprise tier.")
		elif self.tier == "Pro":
			if self.enable_mqtt:
				frappe.throw("IoT/MQTT integration requires Enterprise tier.")
			if self.enable_churn_prediction:
				frappe.throw("Churn Prediction requires Enterprise tier.")


def get_gym_settings():
	"""Helper to fetch cached Gym Settings singleton."""
	return frappe.get_cached_doc("Gym Settings")


def is_tier(tier):
	"""Check if current gym tier meets the minimum required tier."""
	tier_levels = {"Basic": 1, "Pro": 2, "Enterprise": 3}
	settings = get_gym_settings()
	return tier_levels.get(settings.tier, 1) >= tier_levels.get(tier, 1)
