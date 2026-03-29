# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""MQTT Worker for IoT biometric access control (Enterprise tier).

This module runs as a persistent Frappe background worker that subscribes
to MQTT topics from biometric/RFID devices and processes access requests.

Usage:
    bench execute break_and_build.integrations.mqtt_worker.start_mqtt_worker

Requires: paho-mqtt >= 2.1.0
"""

import json
import frappe


def start_mqtt_worker():
	"""Start the persistent MQTT subscriber worker.

	This should be called as a long-running background job.
	It subscribes to device scan topics and processes access requests.
	"""
	try:
		import paho.mqtt.client as mqtt
	except ImportError:
		frappe.log_error(
			title="MQTT Worker Error",
			message="paho-mqtt is not installed. Run: pip install paho-mqtt>=2.1.0",
		)
		return

	settings = frappe.get_cached_doc("Gym Settings")

	if not settings.enable_mqtt:
		frappe.log_error(
			title="MQTT Worker",
			message="MQTT is not enabled in Gym Settings.",
		)
		return

	broker_host = settings.mqtt_broker_host or "localhost"
	broker_port = settings.mqtt_broker_port or 1883
	topic_prefix = settings.mqtt_topic_prefix or "gym/"

	def on_connect(client, userdata, flags, reason_code, properties):
		"""Subscribe to all device scan topics on connect."""
		scan_topic = f"{topic_prefix}+/scans"
		client.subscribe(scan_topic)
		frappe.logger().info(f"MQTT Worker connected. Subscribed to: {scan_topic}")

	def on_message(client, userdata, msg):
		"""Process incoming biometric scan messages."""
		try:
			payload = json.loads(msg.payload.decode())
			biometric_id = payload.get("biometric_id")
			device_id = payload.get("device_id")

			if not biometric_id:
				frappe.logger().warning(f"MQTT: Received message without biometric_id: {payload}")
				return

			# Extract location from topic: gym/{location}/scans
			topic_parts = msg.topic.split("/")
			location = topic_parts[1] if len(topic_parts) >= 3 else "unknown"

			# Process the check-in in a Frappe context
			frappe.init(site=frappe.local.site)
			frappe.connect()

			try:
				from break_and_build.api.checkin import biometric_checkin
				result = biometric_checkin(biometric_id=biometric_id, device_id=device_id)

				# Publish response to control topic
				control_topic = f"{topic_prefix}{location}/control"
				response = {
					"door_status": result.get("door_status", "deny"),
					"member_name": result.get("member_name", ""),
					"reason": result.get("reason", ""),
				}
				client.publish(control_topic, json.dumps(response))

				frappe.logger().info(
					f"MQTT: Biometric {biometric_id} → {result.get('door_status')} "
					f"({result.get('member_name', 'N/A')})"
				)
			finally:
				frappe.destroy()

		except json.JSONDecodeError:
			frappe.logger().error(f"MQTT: Invalid JSON payload: {msg.payload}")
		except Exception as e:
			frappe.logger().error(f"MQTT: Error processing message: {e}")

	# Create MQTT client (Paho 2.x API)
	client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

	# Set credentials if configured
	mqtt_user = settings.mqtt_username
	mqtt_pass = settings.get_password("mqtt_password") if settings.mqtt_password else None
	if mqtt_user:
		client.username_pw_set(mqtt_user, mqtt_pass)

	client.on_connect = on_connect
	client.on_message = on_message

	frappe.logger().info(f"MQTT Worker connecting to {broker_host}:{broker_port}...")
	client.connect(broker_host, broker_port, keepalive=60)
	client.loop_forever()
