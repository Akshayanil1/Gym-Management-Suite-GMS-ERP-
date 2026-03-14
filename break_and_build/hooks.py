app_name = "break_and_build"
app_title = "Break And Build"
app_publisher = "Akshay Anilkumar"
app_description = "Unified Gym Management Tool(UGMT)"
app_email = "akshayy.anill@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "break_and_build",
# 		"logo": "/assets/break_and_build/logo.png",
# 		"title": "Break And Build",
# 		"route": "/break_and_build",
# 		"has_permission": "break_and_build.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/break_and_build/css/break_and_build.css"
# app_include_js = "/assets/break_and_build/js/break_and_build.js"

# include js, css files in header of web template
# web_include_css = "/assets/break_and_build/css/break_and_build.css"
# web_include_js = "/assets/break_and_build/js/break_and_build.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "break_and_build/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "break_and_build/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "break_and_build.utils.jinja_methods",
# 	"filters": "break_and_build.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "break_and_build.install.before_install"
# after_install = "break_and_build.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "break_and_build.uninstall.before_uninstall"
# after_uninstall = "break_and_build.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "break_and_build.utils.before_app_install"
# after_app_install = "break_and_build.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "break_and_build.utils.before_app_uninstall"
# after_app_uninstall = "break_and_build.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "break_and_build.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"break_and_build.tasks.all"
# 	],
# 	"daily": [
# 		"break_and_build.tasks.daily"
# 	],
# 	"hourly": [
# 		"break_and_build.tasks.hourly"
# 	],
# 	"weekly": [
# 		"break_and_build.tasks.weekly"
# 	],
# 	"monthly": [
# 		"break_and_build.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "break_and_build.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "break_and_build.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "break_and_build.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "break_and_build.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["break_and_build.utils.before_request"]
# after_request = ["break_and_build.utils.after_request"]

# Job Events
# ----------
# before_job = ["break_and_build.utils.before_job"]
# after_job = ["break_and_build.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"break_and_build.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

