# Copyright (c) 2026, Akshay Anilkumar and contributors
# For license information, please see license.txt

"""ML Churn Prediction Model for Break & Build Gym ERP.

Uses scikit-learn RandomForestClassifier to predict member churn.
Features: days_since_last_checkin, avg_weekly_attendance,
           contract_days_remaining, total_spend, months_as_member
"""

import frappe
import json
from frappe.utils import today, date_diff, getdate, flt


def get_member_features() -> list[dict]:
	"""Extract ML features from Gym Member, Member Checkin, and Sales Invoice data."""
	members = frappe.get_all(
		"Gym Member",
		filters={"membership_status": ["in", ["Active", "Expired"]]},
		fields=[
			"name", "member_name", "membership_status",
			"membership_start_date", "membership_expiry_date",
			"checkin_count", "customer", "creation",
		],
	)

	features = []
	today_date = getdate(today())

	for member in members:
		# Days since last check-in
		last_checkin = frappe.db.get_value(
			"Member Checkin",
			{"member": member.name},
			"MAX(checkin_time)",
		)
		days_since_last = date_diff(today_date, getdate(last_checkin)) if last_checkin else 999

		# Average weekly attendance
		if member.creation:
			weeks_as_member = max(1, date_diff(today_date, getdate(member.creation)) / 7)
			avg_weekly = flt(member.checkin_count or 0) / weeks_as_member
		else:
			avg_weekly = 0

		# Contract days remaining
		if member.membership_expiry_date:
			contract_remaining = max(0, date_diff(member.membership_expiry_date, today_date))
		else:
			contract_remaining = 0

		# Total spend (from Sales Invoices)
		total_spend = frappe.db.get_value(
			"Sales Invoice",
			{"customer": member.customer, "docstatus": 1},
			"SUM(grand_total)",
		) or 0

		# Months as member
		months_as_member = max(1, date_diff(today_date, getdate(member.creation)) / 30) if member.creation else 1

		# Label: 1 = churned, 0 = retained
		churned = 1 if member.membership_status == "Expired" else 0
		# More nuanced: also label as churned if active but not visiting
		if member.membership_status == "Active" and days_since_last > 30:
			churned = 1

		features.append({
			"member": member.name,
			"member_name": member.member_name,
			"days_since_last_checkin": days_since_last,
			"avg_weekly_attendance": round(avg_weekly, 2),
			"contract_days_remaining": contract_remaining,
			"total_spend": flt(total_spend),
			"months_as_member": round(months_as_member, 1),
			"churned": churned,
		})

	return features


def predict_churn():
	"""Run the churn prediction model and create tasks for high-risk members."""
	try:
		from sklearn.ensemble import RandomForestClassifier
		import numpy as np
	except ImportError:
		frappe.log_error(
			title="Churn Prediction",
			message="scikit-learn or numpy not installed. Run: pip install scikit-learn numpy",
		)
		return

	features_data = get_member_features()

	if len(features_data) < 10:
		frappe.logger().info("Churn Prediction: Not enough data (need at least 10 members).")
		return

	# Prepare feature matrix
	feature_names = [
		"days_since_last_checkin",
		"avg_weekly_attendance",
		"contract_days_remaining",
		"total_spend",
		"months_as_member",
	]

	X = np.array([[f[fn] for fn in feature_names] for f in features_data])
	y = np.array([f["churned"] for f in features_data])

	# Train model
	model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=5)
	model.fit(X, y)

	# Predict churn probability for active members
	settings = frappe.get_cached_doc("Gym Settings")
	threshold = flt(settings.churn_threshold or 75) / 100
	head_coach = settings.head_coach

	active_members = [f for f in features_data if f.get("churned") == 0]

	for member_data in active_members:
		X_member = np.array([[member_data[fn] for fn in feature_names]])
		churn_prob = model.predict_proba(X_member)[0][1]  # Probability of class 1 (churn)
		churn_pct = round(churn_prob * 100, 1)

		if churn_prob >= threshold:
			# Create Churn Prediction Log
			log = frappe.get_doc({
				"doctype": "Churn Prediction Log",
				"member": member_data["member"],
				"prediction_date": today(),
				"churn_probability": churn_pct,
				"features_snapshot": json.dumps({fn: member_data[fn] for fn in feature_names}),
			})

			# Create CRM Task for Head Coach
			if head_coach:
				task = frappe.get_doc({
					"doctype": "Task",
					"subject": f"Retention Intervention: {member_data['member_name']}",
					"description": (
						f"Member **{member_data['member_name']}** ({member_data['member']}) "
						f"has a **{churn_pct}%** churn probability.\n\n"
						f"**Key indicators:**\n"
						f"- Days since last check-in: {member_data['days_since_last_checkin']}\n"
						f"- Avg weekly attendance: {member_data['avg_weekly_attendance']}\n"
						f"- Contract days remaining: {member_data['contract_days_remaining']}\n"
						f"- Total spend: ₹{member_data['total_spend']:,.0f}\n\n"
						f"Please initiate a personal retention outreach."
					),
					"priority": "High",
					"status": "Open",
				})
				task.insert(ignore_permissions=True)
				log.action_taken = "Task Created"
				log.task = task.name

			log.insert(ignore_permissions=True)

	frappe.db.commit()
	frappe.logger().info(
		f"Churn Prediction: Processed {len(active_members)} active members."
	)
