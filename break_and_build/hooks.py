app_name = "break_and_build"
app_title = "Break And Build"
app_publisher = "Akshay Anilkumar"
app_description = "Unified Gym Management Tool(UGMT)"
app_email = "akshayy.anill@gmail.com"
app_license = "mit"

# Apps
# ------------------
# required_apps = ["erpnext"]

# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": "break_and_build",
		"logo": "/assets/break_and_build/images/logo.png",
		"title": "Break & Build",
		"route": "/app/gym-settings",
	}
]

# Includes in <head>
# ------------------
# app_include_css = "/assets/break_and_build/css/gym.css"
# app_include_js = "/assets/break_and_build/js/break_and_build.js"

# Include css in header of web pages
web_include_css = "/assets/break_and_build/css/gym.css"

# Home Pages
# ----------
# home_page = "login"

# Generators
# ----------
# website_generators = ["Web Page"]

# Jinja
# ----------
# jinja = {
# 	"methods": "break_and_build.utils.jinja_methods",
# 	"filters": "break_and_build.utils.jinja_filters"
# }

# Installation
# ------------
# before_install = "break_and_build.install.before_install"
# after_install = "break_and_build.install.after_install"

# Document Events
# ---------------
# doc_events = {}

# Scheduled Tasks
# ---------------
scheduler_events = {
	"daily": [
		"break_and_build.tasks.send_renewal_reminders",
		"break_and_build.tasks.expire_memberships",
		"break_and_build.tasks.run_churn_prediction",
	],
	"hourly": [
		"break_and_build.tasks.auto_checkout_members",
	],
}

# Extend DocType Class
# ------------------------------
# extend_doctype_class = {}

# Overriding Methods
# ------------------------------
# override_whitelisted_methods = {}

# exempt linked doctypes from being automatically cancelled
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# User Data Protection
# --------------------
user_data_fields = [
	{
		"doctype": "Gym Member",
		"filter_by": "email",
		"redact_fields": ["phone", "emergency_contact_phone", "medical_conditions", "biometric_id"],
		"partial": 1,
	},
]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"WhatsApp Log": 90,
# 	"Churn Prediction Log": 365,
# }
