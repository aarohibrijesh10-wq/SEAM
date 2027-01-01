
extends Control

@onready var username_input: LineEdit = $AuthPanel/AuthLayout/UsernameInput
@onready var password_input: LineEdit = $AuthPanel/AuthLayout/PasswordInput
@onready var confirm_password_input: LineEdit = $AuthPanel/AuthLayout/ConfirmPasswordInput

@onready var sign_in_button: Button = $AuthPanel/AuthLayout/SignInButton
@onready var create_account_button: Button = $AuthPanel/AuthLayout/CreateAccountButton

@onready var status_label: Label = $AuthPanel/AuthLayout/StatusLabel

var seam_connection: Node
var chat_root: Control
var is_registering := false


func _ready() -> void:

	seam_connection = get_node("../..")
	chat_root = get_node("../ChatRoot")

	chat_root.hide()

	sign_in_button.pressed.connect(_on_sign_in_pressed)
	create_account_button.pressed.connect(_on_create_account_pressed)

	seam_connection.auth_result_received.connect(_on_auth_result_received)

	show_sign_in_mode()


func show_sign_in_mode() -> void:

	is_registering = false

	confirm_password_input.hide()

	sign_in_button.show()
	sign_in_button.text = "SIGN IN"

	create_account_button.show()
	create_account_button.text = "CREATE ACCOUNT"

	status_label.text = ""


func show_registration_mode() -> void:

	is_registering = true

	confirm_password_input.show()

	sign_in_button.show()
	sign_in_button.text = "BACK TO SIGN IN"

	create_account_button.show()
	create_account_button.text = "SIGN UP"

	status_label.text = ""


func _on_sign_in_pressed() -> void:

	if is_registering:
		show_sign_in_mode()
		return

	var username = username_input.text.strip_edges()
	var password = password_input.text

	if username.is_empty() or password.is_empty():
		status_label.text = "Enter your username and password."
		return

	status_label.text = "Signing in..."

	seam_connection.send_auth_request(
		"login",
		username,
		password
	)


func _on_create_account_pressed() -> void:

	if not is_registering:
		show_registration_mode()
		return

	var username = username_input.text.strip_edges()
	var password = password_input.text
	var confirm_password = confirm_password_input.text

	if username.is_empty() or password.is_empty():
		status_label.text = "Enter your username and password."
		return

	if password.length() < 8:
		status_label.text = "Password must contain at least 8 characters."
		return

	if password != confirm_password:
		status_label.text = "Passwords do not match."
		return

	status_label.text = "Creating your account..."

	seam_connection.send_auth_request(
		"register",
		username,
		password
	)


func _on_auth_result_received(
	success: bool,
	action: String,
	message: String
) -> void:

	status_label.text = message

	if success:
		password_input.clear()
		confirm_password_input.clear()

		hide()
		chat_root.show()

	else:
		print("Authentication failed: ", action)
